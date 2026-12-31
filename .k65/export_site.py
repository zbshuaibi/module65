"""Export the generated catalog and its Git-tracked assets to a new directory."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('destination', type=Path, help='New output directory')
dest = parser.parse_args().destination
root = Path(__file__).resolve().parent.parent
tracked = set(subprocess.check_output(['git', 'ls-files', '-z'], cwd=root).decode().split('\0'))
html = (root / 'index.html').read_text()
prefix, body = html.split('const catalog=', 1)
catalog, end = json.JSONDecoder().raw_decode(body)
assets = {}


def asset(name):
    source = root / name
    if name not in tracked or not source.is_file() or source.resolve() != source:
        raise SystemExit(f'检查未跟踪、缺失或链接文件: {name}')
    target = name.removeprefix('.k65/')
    assets[target] = source
    return target


skipped = set()
for item in catalog:
    item['imgs'] = [asset(name) for name in item['imgs']]
    if item['viewer']:
        item['viewer'] = asset(item['viewer'])
    files = []
    for entry in item['files']:
        name = entry['path']
        if name.lower().endswith('.zip'):
            skipped.add(name)
            continue
        entry['path'] = asset(name)
        files.append(entry)
    item['files'] = files

dest.mkdir(parents=True, exist_ok=False)
for name, source in assets.items():
    target = dest / name
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
data = json.dumps(catalog, ensure_ascii=False).replace('<', r'\u003c')
(dest / 'index.html').write_text(prefix + 'const catalog=' + data + body[end:])
print(f'{dest}: {len(catalog)} 个版本，{len(assets)} 个资源，跳过 {len(skipped)} 个ZIP')
