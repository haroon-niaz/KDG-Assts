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
         'earrings', 'ears', 'glasses', 'face', 'wings', 'back',
         'hijab', 'scarf', 'forehead', 'tikka', 'nose', 'bangles', 'wrists', 'mehndi', 'handArt',
         'dupatta', 'drape', 'nails', 'nailArt'}
# Items drawn inside the game itself. Challenges can use these ids too.
BUILT_IN_ITEMS = {
    'party', 'sundress', 'gown', 'tshirt', 'blouse', 'hoodie', 'skirt', 'jeans', 'shorts',
    'sneakers', 'boots', 'partyshoes', 'crown', 'sunhat', 'beanie', 'bow', 'handbag',
    'umbrella', 'wand', 'necklace', 'scarf', 'sunglasses', 'heartglasses', 'tutu', 'kameez',
    'mermaid', 'rainbow', 'raincoat', 'frock', 'tiara', 'flowercrown', 'catears', 'balloon',
    'teddy', 'icecream', 'bouquet', 'dupatta', 'starpendant', 'starglasses', 'roundglasses',
    'fairywings', 'butterflywings', 'cape',
}
ICONS = {'rain', 'sun', 'snow', 'beach', 'school', 'birthday', 'party', 'wedding', 'moon',
         'ballet', 'magic', 'hero', 'garden', 'color', 'star', 'heart', 'night'}
WEATHER = {'none', 'rain', 'snow', 'sun', 'confetti', 'hearts', 'sparkle', 'night'}
HABIT_ICONS = {'clean_hands', 'water_drop', 'soap', 'bubbles', 'shower', 'towel', 'timer', 'drink', 'smile',
               'sun', 'wash_face', 'clothes', 'breakfast', 'school_bag', 'bath', 'pajamas', 'book', 'bed',
               'moon', 'food', 'toys', 'wave', 'star', 'heart', 'toothbrush'}
errors = []


def check_svg(path, w=300, h=600):
    full = os.path.join(ROOT, path)
    if not os.path.isfile(full):
        errors.append(f'missing file: {path}')
        return
    try:
        root = ET.parse(full).getroot()
    except ET.ParseError as e:
        errors.append(f'{path}: not valid SVG ({e})')
        return
    if root.get('width') != str(w) or root.get('height') != str(h):
        errors.append(f'{path}: must have width="{w}" height="{h}"')
    if root.get('viewBox', '').split() != ['0', '0', str(w), str(h)]:
        errors.append(f'{path}: must have viewBox="0 0 {w} {h}"')
    if any(tag in open(full, encoding='utf-8').read() for tag in ('<image', '<filter', '<mask', '<text')):
        errors.append(f'{path}: images, filters, masks and text are not supported; use plain shapes')


with open(os.path.join(ROOT, 'catalog.json'), encoding='utf-8') as f:
    cat = json.load(f)

if not isinstance(cat.get('version'), int):
    errors.append('catalog.json: "version" must be a whole number')
palette = cat.get('palette', {})
ids = set()
for item in cat.get('items', []) + cat.get('rewards', []):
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
for r in cat.get('rewards', []):
    if not isinstance(r.get('stars'), int) or r['stars'] < 1:
        errors.append(f'reward {r.get("id", "?")}: "stars" must be a whole number, 1 or more')

known_items = BUILT_IN_ITEMS | ids
challenge_ids = set()
for ch in cat.get('challenges', []):
    cid = ch.get('id', '?')
    if cid in challenge_ids:
        errors.append(f'challenge {cid}: id used twice')
    challenge_ids.add(cid)
    for key in ('id', 'icon', 'say', 'goals', 'cheer'):
        if key not in ch:
            errors.append(f'challenge {cid}: missing "{key}"')
    if ch.get('icon') not in ICONS:
        errors.append(f'challenge {cid}: unknown icon "{ch.get("icon")}" (use one of {", ".join(sorted(ICONS))})')
    if ch.get('weather', 'none') not in WEATHER:
        errors.append(f'challenge {cid}: unknown weather "{ch.get("weather")}" (use one of {", ".join(sorted(WEATHER))})')
    if not ch.get('goals'):
        errors.append(f'challenge {cid}: needs at least one goal')
    for n, g in enumerate(ch.get('goals', []), 1):
        where = f'challenge {cid}, goal {n}'
        if not any(g.get(k) for k in ('items', 'slots', 'colors')):
            errors.append(f'{where}: needs "items", "slots" or "colors"')
        if not g.get('hint'):
            errors.append(f'{where}: missing "hint"')
        for i in g.get('items', []):
            if i not in known_items:
                errors.append(f'{where}: unknown item "{i}"')
        for sl in g.get('slots', []):
            if sl not in SLOTS:
                errors.append(f'{where}: unknown slot "{sl}"')
        for c in g.get('colors', []):
            if c not in palette:
                errors.append(f'{where}: color "{c}" is not in "palette"')

habit_ids = set()
for h in cat.get('habits', []):
    hid = h.get('id', '?')
    if hid in habit_ids:
        errors.append(f'habit {hid}: id used twice')
    habit_ids.add(hid)
    for key in ('id', 'icon', 'say', 'steps', 'cheer'):
        if key not in h:
            errors.append(f'habit {hid}: missing "{key}"')
    if len(h.get('steps', [])) < 2:
        errors.append(f'habit {hid}: needs at least 2 steps')
    for n, st in enumerate([h] + h.get('steps', [])):
        if st.get('icon') not in HABIT_ICONS:
            where = f'habit {hid}' + (f', step {n}' if n else '')
            errors.append(f'{where}: unknown icon "{st.get("icon")}" (use one of {", ".join(sorted(HABIT_ICONS))})')
        if n and not st.get('say'):
            errors.append(f'habit {hid}, step {n}: missing "say"')

for letter, w in cat.get('tracingWords', {}).items():
    if len(letter) != 1 or not letter.isalpha():
        errors.append(f'tracingWords: "{letter}" should be a single letter')
    if not w.get('word'):
        errors.append(f'tracingWords {letter}: missing "word"')
    if w.get('item') and w['item'] not in known_items:
        errors.append(f'tracingWords {letter}: unknown item "{w["item"]}"')

for h in cat.get('hairStyles', []):
    check_svg(h.get('back', ''))
    check_svg(h.get('front', ''))
for key in ('lipStyles', 'eyeShadowStyles', 'lashStyles'):
    for s in cat.get(key, []):
        check_svg(s.get('file', ''))
# Backgrounds are 600 x 1000, face stickers 100 x 100, placeable things 200 x 200.
for key, (w, h) in (('backgrounds', (600, 1000)), ('faceStickers', (100, 100)), ('decorations', (200, 200))):
    seen = set()
    for s in cat.get(key, []):
        for k in ('id', 'name', 'file'):
            if k not in s:
                errors.append(f'{key}: an entry is missing "{k}"')
        if s.get('id') in seen:
            errors.append(f'{key}: duplicate id {s.get("id")}')
        seen.add(s.get('id'))
        check_svg(s.get('file', ''), w, h)

if errors:
    print('Problems found:')
    for e in errors:
        print(' -', e)
    sys.exit(1)
print(f'All good: version {cat["version"]}, {len(cat.get("items", []))} items, '
      f'{len(cat.get("rewards", []))} rewards, {len(cat.get("challenges", []))} challenges, '
      f'{len(cat.get("habits", []))} habits, {len(cat.get("backgrounds", []))} backgrounds, '
      f'{len(cat.get("faceStickers", []))} face stickers, {len(cat.get("decorations", []))} things to place.')
