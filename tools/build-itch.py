"""Build desktop releases in an isolated copy; never start Ren'Py on real saves."""
import argparse
import hashlib
import os
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import tarfile
import tempfile
import zipfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sdk', type=Path, default=Path(r'C:\Program Files (x86)\renpy-8.5.3-sdk'))
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[1]
    temp_root = Path('X:/dev-tmp/Requirements-Whisper/itch-build')
    if not Path('X:/').is_dir():
        raise SystemExit('X: unavailable; refusing to create build intermediates on C:.')
    temp_root.mkdir(parents=True, exist_ok=True)
    args.output.mkdir(parents=True, exist_ok=True)
    python = args.sdk / 'lib/py3-windows-x86_64/python.exe'
    renpy = args.sdk / 'renpy.py'
    # Only tracked runtime files enter the staging area. Docs, credentials,
    # screenshots and untracked author files cannot enter a distribution.
    tracked = subprocess.check_output(['git', 'ls-files', '-z'], cwd=repo).decode().split('\0')
    with tempfile.TemporaryDirectory(prefix='release-', dir=temp_root) as temp:
        stage = Path(temp)
        project = stage / 'project'
        for name in tracked:
            p = PurePosixPath(name)
            if not name or not (name.startswith('game/') or name in ('project.json', 'icon.ico', 'icon.icns')):
                continue
            if any(part.startswith('.') for part in p.parts) or any(part in ('saves', 'cache', 'tests', '__pycache__') for part in p.parts):
                continue
            source = repo / name
            if source.is_symlink() or not source.is_file():
                raise RuntimeError('Missing or linked tracked runtime file: ' + name)
            target = project / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
        env = dict(os.environ, RENPY_PATH_TO_SAVES=str(stage / 'saves'), TEMP=str(stage), TMP=str(stage))
        lint = subprocess.run([str(python), str(renpy), str(project), 'lint'], env=env, capture_output=True, text=True, check=True)
        print(lint.stdout, flush=True)
        preamble = lint.stdout.split('Statistics:')[0]
        if any(line.strip() and 'lint report, generated at' not in line for line in preamble.splitlines()):
            raise RuntimeError('Lint reported problems; upload blocked.')
        packages = stage / 'packages'
        subprocess.run([str(python), str(renpy), str(args.sdk / 'launcher'), 'distribute', str(project),
                        '--package', 'win', '--package', 'linux', '--package', 'mac', '--destination', str(packages)], env=env, check=True)
        archives = sorted(p for p in packages.iterdir() if p.name.endswith(('.zip', '.tar.bz2')))
        if len(archives) != 3:
            raise RuntimeError('Expected Windows, Linux and macOS archives.')
        for archive in archives:
            if archive.suffix == '.zip':
                with zipfile.ZipFile(archive) as z:
                    names = z.namelist()
                    if z.testzip() is not None:
                        raise RuntimeError('ZIP CRC failure: ' + archive.name)
            else:
                with tarfile.open(archive) as t:
                    names = t.getnames()
            paths = [PurePosixPath(n) for n in names]
            for p in paths:
                if any(part.startswith('.env') or part in ('saves', '.git', '.test-saves') for part in p.parts):
                    raise RuntimeError('Forbidden release entry: ' + str(p))
                if any(str(p).startswith(prefix) or ('/' + prefix) in str(p) for prefix in ('game/tests/', 'docs/', 'tools/')):
                    raise RuntimeError('Development entry in release: ' + str(p))
            if not any(n.endswith('/game/script.rpyc') for n in names):
                raise RuntimeError('Compiled entry point missing: ' + archive.name)
            if '-win.' in archive.name and not any(n.endswith('/TheRequirementsWhisperer.exe') for n in names):
                raise RuntimeError('Windows executable missing.')
            # hashlib.file_digest só existe do Python 3.11 em diante.
            sha = hashlib.sha256()
            with archive.open('rb') as stream:
                for block in iter(lambda: stream.read(1024 * 1024), b''):
                    sha.update(block)
            digest = sha.hexdigest()
            destination = args.output / archive.name
            shutil.copy2(archive, destination)
            destination.with_name(destination.name + '.sha256').write_text(digest + '  ' + destination.name + '\n', encoding='utf-8')
            print('VERIFIED', destination, destination.stat().st_size, digest, flush=True)


if __name__ == '__main__':
    main()
