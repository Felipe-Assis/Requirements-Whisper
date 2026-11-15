"""Upload verified desktop archives using a local dotenv credential."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess
import tarfile
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', help='itch.io username/game-slug')
    parser.add_argument('--packages', type=Path, required=True)
    parser.add_argument('--channel', action='append', choices=('windows', 'linux', 'osx', 'web'), help='Upload only selected channels; defaults to all desktop channels.')
    parser.add_argument('--status-only', action='store_true', help='Check selected channels without uploading.')
    parser.add_argument('--env-file', type=Path, default=Path(__file__).resolve().parents[1] / 'docs/.env')
    parser.add_argument('--butler', default=r'C:\Program Files (x86)\butler-windows-amd64\butler.exe')
    args = parser.parse_args()
    if not re.fullmatch(r'[\w-]+/[\w-]+', args.project):
        parser.error('Use username/game-slug as the project.')
    entries = {}
    for line in args.env_file.read_text(encoding='utf-8-sig').splitlines():
        line = line.strip()
        if line and not line.startswith('#') and '=' in line:
            key, value = line.split('=', 1)
            entries[key.strip()] = value.strip().strip('\"\'')
    credential = next((entries[k] for k in ('BUTLER_API_KEY', 'ITCH_API_KEY', 'ITCHIO_API_KEY') if entries.get(k)), None)
    if not credential and len(entries) == 1:
        credential = next(iter(entries.values()))
    if not credential:
        raise SystemExit('No itch.io credential found in local dotenv file.')
    env = dict(os.environ, BUTLER_API_KEY=credential)
    archives = []
    selected = args.channel or ['windows', 'linux', 'osx']
    if args.status_only:
        for channel in selected:
            subprocess.run([args.butler, 'status', args.project + ':' + channel], env=env, check=True)
        return
    for channel, suffix in (('windows', '-win.zip'), ('linux', '-linux.tar.bz2'), ('osx', '-mac.zip'), ('web', '-web.zip')):
        if channel not in selected:
            continue
        matches = list(args.packages.glob('*' + suffix))
        if len(matches) != 1:
            raise SystemExit('Expected one verified archive for ' + channel)
        archive = matches[0]
        expected = archive.with_name(archive.name + '.sha256').read_text().split()[0]
        with archive.open('rb') as stream:
            actual = hashlib.file_digest(stream, 'sha256').hexdigest()
        if actual != expected:
            raise SystemExit('Checksum mismatch: ' + archive.name)
        version = archive.name.removeprefix('TheRequirementsWhisperer-').removesuffix(suffix)
        archives.append((channel, archive, version))
    for channel, archive, version in archives:
        command = [args.butler, 'push']
        target = args.project + ':' + channel
        root = Path('X:/dev-tmp/Requirements-Whisper/itch-upload')
        if not Path('X:/').is_dir():
            raise SystemExit('X: unavailable for isolated upload intermediates.')
        root.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix=channel + '-', dir=root) as temporary:
            push_env = dict(env, TEMP=temporary, TMP=temporary)
            if channel == 'linux':
                # Butler accepts ZIPs and directories. Passing a tar.bz2 would
                # publish one opaque archive instead of an installable game tree.
                source = Path(temporary) / 'source'
                source.mkdir()
                with tarfile.open(archive) as package:
                    package.extractall(source, filter='data')
                # NTFS cannot retain POSIX executable bits; Butler detects
                # ELF binaries and launcher scripts when building its manifest.
                subprocess.run(command + [str(source), target, '--userversion', version, '--fix-permissions'], env=push_env, check=True)
            else:
                subprocess.run(command + [str(archive), target, '--userversion', version], env=push_env, check=True)
    for channel in selected:
        subprocess.run([args.butler, 'status', args.project + ':' + channel], env=env, check=True)


if __name__ == '__main__':
    main()
