"""Build a compact itch.io HTML5 release without touching the author's saves.

Requires Pillow and soundfile (0.13 or later) for staging-only WebP and Vorbis encoding. The official 8.5.3 web runtime
is installed into the matching SDK after its published SHA256 is verified.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import tempfile
import urllib.request
import warnings
import zipfile

from PIL import Image

from web_retoma import corrige_pacote


RUNTIME_URL = 'https://www.renpy.org/dl/8.5.3/renpy-8.5.3-web.zip'
# https://www.renpy.org/dl/8.5.3/checksums.txt
RUNTIME_SHA256 = '954db897e65f51ea63cb2fb7b203d02be0447f4e22069514020bbe6c6691fdfc'


def digest(path):
    with path.open('rb') as stream:
        sha = hashlib.sha256()
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            sha.update(block)
        return sha.hexdigest()


def forbidden(name):
    p = PurePosixPath(name)
    return p.is_absolute() or '..' in p.parts or any(
        part.startswith('.env') or part in ('saves', '.git', '.test-saves', 'tests', 'docs', 'tools')
        for part in p.parts)


def keep_original(path):
    # O ateliê e o mar leem valores dos pixels. Um ZIP antigo pode conter mapas com perdas.
    return any(folder in path.parts for folder in ('gui', 'atelie', 'movimento', 'mar'))


def compact_image(path):
    # SDL_image detects the image signature, so existing .png paths remain valid.
    if keep_original(path):
        return
    if path.suffix.lower() == '.webp' and path.stat().st_size < 30_000:
        return
    with Image.open(path) as image:
        if getattr(image, 'is_animated', False):
            return
        stream = io.BytesIO()
        image.save(stream, format='WEBP', quality=64, method=4)
        encoded = stream.getvalue()
    if len(encoded) < path.stat().st_size:
        path.write_bytes(encoded)


def reuse_images(archive_path, stage, sources, pending):
    expected = archive_path.with_name(archive_path.name + '.sha256').read_text().split()[0]
    if digest(archive_path) != expected:
        raise RuntimeError('Cached media ZIP checksum mismatch.')
    manifest = archive_path.with_name(archive_path.name + '.media.json')
    cache = json.loads(manifest.read_text(encoding='utf-8')) if manifest.exists() else {}
    if cache.get('zip') != expected:
        print('Sem hashes de origem para este ZIP. Refazendo todas as imagens.')
        return

    with zipfile.ZipFile(archive_path) as previous:
        cached_game = stage / 'cached-game.zip'
        with previous.open('game.zip') as source, cached_game.open('wb') as target:
            shutil.copyfileobj(source, target)
        with zipfile.ZipFile(cached_game) as inner:
            outer_names, inner_names = set(previous.namelist()), set(inner.namelist())
            for name, sha in sources.items():
                if cache['sources'].get(name) != sha:
                    print('Imagem nova ou alterada, refazendo:', name)
                    continue
                # As regras do pacote deixam algumas imagens de fora, e o manifesto guarda o hash delas mesmo assim.
                if name not in outer_names | inner_names:
                    continue
                archive = previous if name in outer_names else inner
                with archive.open(name) as source, pending[name].open('wb') as target:
                    shutil.copyfileobj(source, target)
                del pending[name]


def prepare_images(project, images, reuse_media):
    # Hash the staged originals before replacing any of them with WebP bytes.
    pending = {p.relative_to(project).as_posix(): p for p in images if not keep_original(p)}
    sources = {name: digest(path) for name, path in pending.items()}
    if reuse_media:
        reuse_images(reuse_media, project.parent, sources, pending)
    with ThreadPoolExecutor(max_workers=4) as workers:
        list(workers.map(compact_image, pending.values()))
    return sources


def progressive_rules(project, images):
    # Ren'Py uses the first match. Keep explicit exclusions and the audio rules.
    rules = project / 'progressive_download.txt'
    original = rules.read_text(encoding='utf-8')
    candidates = (p for p in images if 'gui' not in p.parts)
    largest = sorted(candidates, key=lambda p: (-p.stat().st_size, p.as_posix()))[:500]
    allow = ''.join('+ image ' + p.relative_to(project).as_posix() + '\n' for p in largest)
    rules.write_text(original.replace('+ image game/**', allow + '- image game/**'), encoding='utf-8')


def keep_web_voices(project):
    # A versão do navegador leva só as cenas inteiras com voz. As outras ficam na de computador.
    # Os áudios do Papo entram: são poucos, e sem o arquivo a mensagem perde o botão Ouvir.
    lines = json.loads((project / 'game/data/voz_cena.json').read_text(encoding='utf-8')).items()
    keep = {line['arquivo'] for key, line in lines if line['grupo'] in ('cena', 'fora-do-higgs')
            or key == 'abertura_manha_ba2ccc03'}
    for path in (project / 'game/audio/voz').rglob('*.ogg'):
        if path.relative_to(project / 'game').as_posix() not in keep and not path.name.startswith('papo_'):
            path.unlink()


def check_limits(count, total, largest):
    # https://itch.io/docs/creators/html5#zip-file-requirements
    for label, value, limit in (('arquivos', count, 1000), ('bytes no total', total, 500_000_000),
                                ('bytes no maior arquivo', largest, 200_000_000)):
        if value > limit:
            raise RuntimeError(f'Limite do itch.io excedido ({label}): {value} de {limit}.')
        if value * 10 >= limit * 9:
            warnings.warn(f'Pacote web com {value / limit:.1%} do limite de {label} ({value} de {limit}).')


def compact_sounds(project):
    # O navegador e o motor reconhecem o som pelo conteúdo. O nome .wav fica, porque o jogo inteiro o cita.
    # Vorbis é o mesmo formato das trilhas e das falas. IMA ADPCM não abriu no Chromium.
    import soundfile
    wavs = sorted((project / 'game/audio').rglob('*.wav'))
    before = sum(path.stat().st_size for path in wavs)
    for path in wavs:
        data, rate = soundfile.read(path, always_2d=True)
        stream = io.BytesIO()
        with soundfile.SoundFile(stream, 'w', rate, data.shape[1], format='OGG', subtype='VORBIS',
                                 compression_level=0.4) as ogg:
            for start in range(0, len(data), 4096):  # a libsndfile do Windows cai com blocos grandes
                ogg.write(data[start:start + 4096])
        if stream.tell() and len(stream.getvalue()) < path.stat().st_size:
            path.write_bytes(stream.getvalue())
    print('WAV payload:', len(wavs), 'files;', before, '->', sum(path.stat().st_size for path in wavs), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sdk', type=Path, default=Path(r'C:\Program Files (x86)\renpy-8.5.3-sdk'))
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--reuse-media', type=Path,
                        help='Reuse unchanged images from a prior ZIP with its .sha256 and .media.json files.')
    args = parser.parse_args()
    if not importlib.util.find_spec('soundfile'):
        raise SystemExit('Falta o soundfile neste Python. Veja docs/itch-release.md, "Repetir a publicação".')
    repo = Path(__file__).resolve().parents[1]
    if not Path('X:/').is_dir():
        raise SystemExit('X: unavailable; refusing to create intermediates on C:.')
    temp_root = Path('X:/dev-tmp/Requirements-Whisper/itch-web-build')
    temp_root.mkdir(parents=True, exist_ok=True)
    args.output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='release-', dir=temp_root) as temp:
        stage = Path(temp)
        sdk_hash = (args.sdk / 'launcher/game/web_hash.txt').read_text().strip()
        runtime = args.sdk / 'web'
        if not runtime.is_dir():
            download = stage / 'runtime.zip'
            urllib.request.urlretrieve(RUNTIME_URL, download)
            if digest(download) != RUNTIME_SHA256:
                raise RuntimeError('Official web runtime checksum mismatch.')
            with zipfile.ZipFile(download) as archive:
                if any(not n.startswith('web/') or forbidden(n) for n in archive.namelist()):
                    raise RuntimeError('Unexpected path in official runtime.')
                archive.extractall(stage / 'runtime')
            if (stage / 'runtime/web/hash.txt').read_text().strip() != sdk_hash:
                raise RuntimeError('Web runtime does not match installed SDK.')
            shutil.copytree(stage / 'runtime/web', runtime)
        if (runtime / 'hash.txt').read_text().strip() != sdk_hash:
            raise RuntimeError('Installed web runtime does not match SDK.')
        project = stage / 'project'
        tracked = subprocess.check_output(['git', 'ls-files', '-z'], cwd=repo).decode().split('\0')
        root_files = {'project.json', 'icon.ico', 'icon.icns', 'progressive_download.txt',
                      'web-icon.png', 'web-presplash.png', 'web-presplash.jpg', 'web-presplash.webp'}
        for name in tracked:
            p = PurePosixPath(name)
            if not name or not (name.startswith('game/') or name in root_files):
                continue
            if any(part.startswith('.') or part in ('saves', 'cache', 'tests', '__pycache__') for part in p.parts):
                continue
            source = repo / name
            if source.is_symlink() or not source.is_file():
                raise RuntimeError('Missing or linked runtime file: ' + name)
            target = project / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
        keep_web_voices(project)
        images = [p for p in (project / 'game').rglob('*') if p.suffix.lower() in ('.png', '.webp')]
        before = sum(p.stat().st_size for p in images)
        sources = prepare_images(project, images, args.reuse_media)
        # Use the game's existing artwork for the HTML loader as well.
        shutil.copy2(project / 'game/gui/main_menu_conceitual_2026.png', project / 'web-presplash.png')
        # Sem isto, quem instala o jogo pelo navegador recebe o ícone padrão do Ren'Py.
        shutil.copy2(repo / 'game/gui/window_icon.png', project / 'web-icon.png')
        print('PNG/WebP payload:', before, '->', sum(p.stat().st_size for p in images), flush=True)
        compact_sounds(project)
        progressive_rules(project, images)
        env = dict(os.environ, RENPY_PATH_TO_SAVES=str(stage / 'saves'), TEMP=str(stage), TMP=str(stage))
        python = args.sdk / 'lib/py3-windows-x86_64/python.exe'
        renpy = args.sdk / 'renpy.py'
        lint = subprocess.run([str(python), str(renpy), str(project), 'lint'], env=env,
                              capture_output=True, text=True, check=True)
        print(lint.stdout, flush=True)
        if any(line.strip() and 'lint report, generated at' not in line
               for line in lint.stdout.split('Statistics:')[0].splitlines()):
            raise RuntimeError('Lint reported problems.')
        web = stage / 'web'
        build = subprocess.run([str(python), str(renpy), str(args.sdk / 'launcher'), 'web_build',
                                str(project), '--destination', str(web)], env=env,
                               capture_output=True, text=True)
        if build.returncode:
            print((build.stdout + build.stderr)[-12000:], flush=True)
            build.check_returncode()
        archive_path = stage / 'web-retoma.zip'
        corrige_pacote(web.with_suffix('.zip'), archive_path)
        with zipfile.ZipFile(archive_path) as archive:
            entries = [p for p in archive.infolist() if not p.is_dir()]
            if archive.testzip() or 'index.html' not in archive.namelist() or 'game.zip' not in archive.namelist():
                raise RuntimeError('Invalid web ZIP or missing entry point.')
            total = sum(p.file_size for p in entries)
            largest = max(p.file_size for p in entries)
            print('HTML5 limits:', len(entries), 'files;', total, 'bytes total;', largest, 'largest file', flush=True)
            check_limits(len(entries), total, largest)
            if any(forbidden(p.filename) or len(p.filename) > 240 for p in entries):
                raise RuntimeError('Forbidden entry or overlong web path.')
        with zipfile.ZipFile(web / 'game.zip') as inner:
            if inner.testzip() or 'game/script.rpyc' not in inner.namelist():
                raise RuntimeError('Invalid nested game.zip or missing compiled entry point.')
            if any(forbidden(n) for n in inner.namelist()):
                raise RuntimeError('Forbidden nested game.zip entry.')
        options = (project / 'game/options.rpy').read_text(encoding='utf-8')
        match = re.search(r'^define config\.version = "([^"/\\]+)"', options, re.MULTILINE)
        if not match:
            raise RuntimeError('Cannot determine release version.')
        destination = args.output / ('TheRequirementsWhisperer-' + match.group(1) + '-web.zip')
        shutil.copy2(archive_path, destination)
        sha = digest(destination)
        destination.with_name(destination.name + '.sha256').write_text(sha + '  ' + destination.name + '\n')
        destination.with_name(destination.name + '.media.json').write_text(
            json.dumps({'zip': sha, 'sources': sources}, sort_keys=True), encoding='utf-8')
        print('VERIFIED', destination, destination.stat().st_size, sha, flush=True)


if __name__ == '__main__':
    main()
