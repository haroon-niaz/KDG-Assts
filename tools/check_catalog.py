"""Checks catalog.json and the SVG files before they reach the phone.

Run:  python tools/check_catalog.py
GitHub runs this automatically on every push.
"""
import json
import os
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.join(os.path.dirname(__file__), '..')
SLOTS = {'dress', 'top', 'bottom', 'shoes', 'hat', 'bag', 'hand', 'necklace', 'neck',
         'earrings', 'ears', 'glasses', 'face', 'wings', 'back'}
errors = []


def check_svg(path):
    full = os.path.join(ROOT, path)
    if not os.path.isfile(full):
        errors.append(f'missing file: {path}')
        return
    try:
        root = ET.parse(full).getroot()
    except ET.ParseError as e:
        errors.append(f'{path}: not valid SVG ({e})')
        return
    if root.get('width') != '300' or root.get('height') != '600':
        errors.append(f'{path}: must have width="300" height="600"')
    if root.get('viewBox', '').split() != ['0', '0', '300', '600']:
        errors.append(f'{path}: must have viewBox="0 0 300 600"')
    if any(tag in open(full, encoding='utf-8').read() for tag in ('<image', '<filter', '<mask', '<text')):
        errors.append(f'{path}: images, filters, masks and text are not supported; use plain shapes')


with open(os.path.join(ROOT, 'catalog.json'), encoding='utf-8') as f:
    cat = json.load(f)

if not isinstance(cat.get('version'), int):
    errors.append('catalog.json: "version" must be a whole number')
palette = cat.get('palette', {})
ids = set()
for item in cat.get('items', []):
    iid = item.get('id', '?')
    if iid in ids:
        errors.append(f'item {iid}: id used twice')
    ids.add(iid)
    for key in ('id', 'name', 'slot', 'file', 'bounds', 'colors'):
        if key not in item:
            errors.append(f'item {iid}: missing "{key}"')
    if item.get('slot') not in SLOTS:
        errors.append(f'item {iid}: unknown slot "{item.get("slot")}"')
    if len(item.get('bounds', [])) != 4:
        errors.append(f'item {iid}: "bounds" needs 4 numbers [left, top, right, bottom]')
    for c in item.get('colors', []):
        if c not in palette:
            errors.append(f'item {iid}: color "{c}" is not in "palette"')
    check_svg(item.get('file', ''))
for h in cat.get('hairStyles', []):
    check_svg(h.get('back', ''))
    check_svg(h.get('front', ''))
for key in ('lipStyles', 'eyeShadowStyles', 'lashStyles'):
    for s in cat.get(key, []):
        check_svg(s.get('file', ''))

if errors:
    print('Problems found:')
    for e in errors:
        print(' -', e)
    sys.exit(1)
print(f'All good: version {cat["version"]}, {len(cat.get("items", []))} items.')
