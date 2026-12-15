"""Build versioned plugin assets and merge the Dalamud catalog by InternalName."""
import calendar
import hashlib
import json
import os
import re
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile, ZIP_DEFLATED, ZipInfo


def require(ok, message):
    if not ok:
        raise ValueError(message)


def version(text):
    require(re.fullmatch(r'[0-9]+(?:\.[0-9]+){3}', text), 'Invalid assembly version')
    return tuple(map(int, text.split('.')))


def distributions(root):
    for dist in sorted((root / 'plugins').iterdir()):
        if dist.is_dir():
            yield dist.name, dist, False
            yield dist.name, dist / 'testing', True


def clear_testing(meta):
    for key in ('TestingAssemblyVersion', 'TestingDalamudApiLevel', 'TestingChangelog', 'DownloadLinkTesting'):
        meta.pop(key, None)


def package(repo, root=Path('.')):
    require(re.fullmatch(r'[A-Za-z0-9-]+/[A-Za-z0-9_.-]+', repo), 'Invalid repository')
    catalog = json.loads((root / 'repo.json').read_text(encoding='utf-8'))
    current = {entry['InternalName']: entry for entry in catalog}
    require(len(current) == len(catalog), 'Duplicate plugin name')
    out = root / 'out'
    out.mkdir(exist_ok=True)
    updates = []
    for name, dist, testing in distributions(root):
        require(re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_.-]*', name), 'Invalid plugin name')
        binary_path, source_path = dist / (name + '.zip'), dist / 'source.zip'
        if not binary_path.exists() and not source_path.exists():
            if testing:
                if name in current:
                    clear_testing(current[name])
                continue
            require(name not in current, 'Missing distribution for ' + name)
            continue  # Documentation may precede the first release.
        require(binary_path.is_file() and source_path.is_file(),
                f'{name} needs both {name}.zip and source.zip')
        dll, manifest = name + '.dll', name + '.json'
        required = {dll, manifest, 'README.md', 'NOTICE.md', 'LICENSE.txt'}
        if name == 'BmrPrecision':
            required.update({'0Harmony.dll', 'Harmony-LICENSE.txt', 'THIRD-PARTY-NOTICES.txt'})
        with ZipFile(binary_path) as z:
            prefix = name + '/' if name + '/' + manifest in z.namelist() else ''
            names = [p for p in z.namelist() if p != name + '/']
            require(len(names) == len(set(names)) and all(p.startswith(prefix) for p in names), 'Invalid ZIP layout')
            files = {p[len(prefix):]: z.read(p) for p in names}
            require(required <= files.keys() <= required | {name + '.deps.json'}, 'Unexpected runtime files')
            if name == 'BmrPrecision':
                require(hashlib.sha256(files['0Harmony.dll']).hexdigest() ==
                        '0e6b8ffe77e90a7f9a52cfafd1a71049527b9a06709212628e8053f8e0652e04',
                        'Unexpected Harmony build')
            stamp = z.getinfo(prefix + dll).date_time
        meta = json.loads(files[manifest].decode('utf-8-sig'))
        require(meta['InternalName'] == name and meta['Author'] == 'Hoshi', 'Invalid plugin or author')
        require(type(meta['DalamudApiLevel']) is int and meta['DalamudApiLevel'] > 0 and
                files[dll].startswith(b'MZ'), 'Invalid API or DLL')
        ver = meta['AssemblyVersion']
        number = version(ver)
        if testing:
            require(name in current, 'A stable version must exist before testing')
            stable = current[name]
            if number <= version(stable['AssemblyVersion']):
                clear_testing(stable)
                continue
            prior = stable.get('TestingAssemblyVersion')
            if prior:
                require(number >= version(prior), 'Testing version rollback for ' + name)
                if number == version(prior):
                    continue
        elif name in current:
            previous = version(current[name]['AssemblyVersion'])
            require(number >= previous, 'Version rollback for ' + name)
            if number == previous:
                continue
        require(meta.get('RepoUrl') == 'https://github.com/' + repo,
                'Local manifest RepoUrl must match the catalog for testing opt-in')
        changes = meta.get('Changelog')
        require(isinstance(changes, str) and changes.strip(), 'Missing Changelog for ' + name)
        require(changes == changes.strip() and '\r' not in changes, 'Use trimmed LF changelog text')
        short = ver.removesuffix('.0')
        tag = f'{name}-v{short}' + ('-testing' if testing else '')
        folder = out / tag
        folder.mkdir(exist_ok=True)
        source = folder / f'{name}-{short}-source.zip'
        with ZipFile(source_path) as z:
            require(z.testzip() is None and len(z.namelist()) == len(set(z.namelist())), 'Bad source ZIP')
            for path in z.namelist():
                require(path.startswith(name + '/') and '..' not in path.split('/') and chr(92) not in path
                        and not path.lower().endswith(('.dll', '.exe', '.pdb')), 'Unexpected source file')
            documents = ['LICENSE.txt', 'NOTICE.md']
            if name == 'BmrPrecision':
                documents.extend(['Harmony-LICENSE.txt', 'THIRD-PARTY-NOTICES.txt'])
                for item in ('source/HarmonyBuild/Build.csproj', 'source/HarmonyBuild/Program.cs',
                             'source/src/Compatibility/native-contracts.json', 'build.ps1', 'verify.ps1'):
                    require(z.read(name + '/' + item), 'Missing build input: ' + item)
            for document in documents:
                require(files[document].strip() and z.read(name + '/' + document) == files[document],
                        document + ' missing or inconsistent')
            project = ElementTree.fromstring(z.read(f'{name}/source/src/{name}.csproj'))
            require(project.findtext('.//Version') == ver and project.findtext('.//Authors') == meta['Author'],
                    'Source version or author mismatch')
            require(z.read(name + '/source/src/Plugin.cs'), 'Missing source')
            source_meta = json.loads(z.read(f'{name}/source/src/{manifest}'))
            require(source_meta.get('Changelog') == changes, 'Source and runtime changelogs differ')
        source.write_bytes(source_path.read_bytes())
        binary = folder / f'{name}-{short}.zip'
        if not prefix:
            binary.write_bytes(binary_path.read_bytes())
        else:
            with ZipFile(binary, 'w') as z:
                for path, data in sorted(files.items()):
                    z.writestr(ZipInfo(path, stamp), data, compress_type=ZIP_DEFLATED)
        url = 'https://github.com/' + repo
        link = f'{url}/releases/download/{tag}/{binary.name}'
        meta.update(RepoUrl=url, DownloadLinkInstall=link, DownloadLinkUpdate=link, IsHide=False,
                    IsTestingExclusive=False, LastUpdate=str(calendar.timegm(stamp)))
        if (dist / 'icon.png').is_file():
            meta['IconUrl'] = f'https://raw.githubusercontent.com/{repo}/main/plugins/{name}/icon.png'
        if testing:
            stable.update(TestingAssemblyVersion=ver, TestingDalamudApiLevel=meta['DalamudApiLevel'],
                          DownloadLinkTesting=link, IsTestingExclusive=False)
            stable['TestingChangelog'] = changes
        else:
            # Preserve an active, newer preview across intermediate stable releases.
            prior = current.get(name, {})
            if prior.get('TestingAssemblyVersion') and version(prior['TestingAssemblyVersion']) > number:
                for key in ('TestingAssemblyVersion', 'TestingDalamudApiLevel', 'TestingChangelog', 'DownloadLinkTesting'):
                    if key in prior:
                        meta[key] = prior[key]
            current[name] = meta
        # Keep release notes outside the directory uploaded as assets.
        # Both distribution channels use the embedded manifest as the source.
        label = 'テスト版 / Testing' if testing else '変更履歴 / Changelog'
        (out / (tag + '.md')).write_text(f'## {label}\n\n{changes}\n', encoding='utf-8', newline='\n')
        updates.append((tag, binary, source))
    index = out / 'repo.json'
    index.write_text(json.dumps(list(current.values()), ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
    for tag, binary, source in updates:
        (binary.parent / 'SHA256SUMS.txt').write_text(''.join(
            hashlib.sha256(path.read_bytes()).hexdigest() + '  ' + path.name + '\n'
            for path in (binary, source, index)), encoding='utf-8', newline='\n')
    return [tag for tag, *_ in updates]


if __name__ == '__main__':
    for tag in package(os.environ['GITHUB_REPOSITORY']):
        print(tag)
