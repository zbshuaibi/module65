"""Export the generated catalog and its Git-tracked assets to a new directory."""
import argparse
import json
from pathlib import Path
import re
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


def asset(name, viewer=False):
    if viewer:
        if Path(name).suffix != ".html":
            raise SystemExit(f"无效的预览页面: {name}")
    elif Path(name).suffix.lower() not in {'.png', '.jpg', '.jpeg', '.webp'}:
        raise SystemExit(f'仅允许导出预览图片: {name}')
    source = root / name
    if name not in tracked or not source.is_file() or source.resolve() != source:
        raise SystemExit(f'检查未跟踪、缺失或链接文件: {name}')
    target = name.removeprefix('.k65/')
    assets[target] = source
    return target


for item in catalog:
    if 'files' in item:
        raise SystemExit('请先运行 python3 .k65/index.py 刷新版本库')
    if item.get('viewer'):
        item['viewer'] = asset(item['viewer'], viewer=True)
    item['imgs'] = [asset(name) for name in item['imgs']]

dest.mkdir(parents=True, exist_ok=False)
for name, source in assets.items():
    target = dest / name
    target.parent.mkdir(parents=True, exist_ok=True)
    if source.suffix == '.html':
        # Standalone WebGL previews embed their geometry. Omit legacy download links.
        preview = source.read_text()
        preview = preview.replace("$('part').href='ABC'[i]+'/Study.step';", "")
        preview = re.sub(r'<a\b[^>]*>.*?</a>', '', preview, flags=re.I | re.S)
        target.write_text(preview)
    else:
        shutil.copyfile(source, target)
data = json.dumps(catalog, ensure_ascii=False).replace('<', r'\u003c')
(dest / 'index.html').write_text(prefix + 'const catalog=' + data + body[end:])
print(f'{dest}: {len(catalog)} 个版本，{len(assets)} 个预览资源')
