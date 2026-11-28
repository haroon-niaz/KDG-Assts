# Dress Up Fun: items

This repository holds the clothes, accessories, face styles and **learning challenges** for the **Dress Up Fun** game. Each time the game opens with internet, it checks this repository. If there's something new, it downloads it **once** and saves it on the phone. After that, everything works with no internet.

You only need a new APK when the game itself gets a new feature, such as a new tab or a new kind of item. New dresses, tops, earrings, hairstyles, reward items and "Dress for the day" challenges only need to be added here.

## Folders

| Folder | What goes in it | `slot` in catalog.json |
|---|---|---|
| `dresses/` | Dresses and one-piece outfits | `dress` |
| `tops/` | T-shirts, sweaters, jackets | `top` |
| `bottoms/` | Skirts, trousers, shorts | `bottom` |
| `shoes/` | Shoes and boots (both feet in one file) | `shoes` |
| `hats/` | Hats, crowns, headbands, hair bows | `hat` |
| `hats/` | Hijabs and head scarves (worn under a hat) | `hijab` |
| `hats/` | Maang tikka and matha patti (worn with a hat or hijab) | `forehead` |
| `bags/` | Anything held in a hand: bags, toys, wands | `bag` |
| `bags/` | Bangles (worn with something in the hand) | `bangles` |
| `bags/` | Mehndi on the hands (worn with bangles) | `mehndi` |
| `bags/` | Nail art on the fingertips (worn with mehndi, bangles and polish) | `nails` |
| `jewels/` | Necklaces and scarves | `necklace` (or `dupatta` for a drape over the shoulder) |
| `earrings/` | Earrings (both ears in one file) | `earrings` |
| `glasses/` | Glasses and sunglasses | `glasses` |
| `glasses/` | Nose rings (worn with glasses) | `nose` |
| `wings/` | Wings and capes (drawn behind the doll) | `wings` |
| `hair/` | Hairstyles: a `-back.svg` and a `-front.svg` file | listed under `hairStyles` |
| `lips/` | Lip styles | listed under `lipStyles` |
| `eyeshadow/` | Eye shadow styles | listed under `eyeShadowStyles` |
| `lashes/` | Eyelash styles | listed under `lashStyles` |
| `rewards/` | Special items earned with stars (any kind of item) | listed under `rewards` |
| `backgrounds/` | Places around the doll (600 × 1000 page) | listed under `backgrounds` |
| `decorations/` | Things she can place, drag and resize (200 × 200 page) | listed under `decorations` |
| `facestickers/` | Face stickers for the Makeup tab (100 × 100 page) | listed under `faceStickers` |
| `rewards/` | Star rewards, drawn like any other item | listed under `rewards` |
| `_template/` | The doll outline to draw on, plus an example | not used by the game |

Each folder has a short README with the doll's positions for that kind of item, such as where the ears or feet are.

## Making a new item

### 1. Draw it

1. Open `_template/doll-template.svg` in a free vector app such as [Inkscape](https://inkscape.org), [Boxy SVG](https://boxy-svg.com) or Figma. The page is **300 × 600** and the doll stands in the middle.
2. Draw your item on a new layer on top of the doll, so it lines up.
3. Paint it with these three stand-in colors. The game swaps them for whatever color the child picks:

   | Use this color | For | The game turns it into |
   |---|---|---|
   | `#FF00FF` (bright pink) | the main color | the color she picks |
   | `#990099` (dark purple) | outlines and shadows | a darker shade of it |
   | `#FFCCFF` (pale pink) | highlights and patterns | a lighter shade of it |

   Any other color stays as it is, which suits gold buttons or white stars. If you edit the file as text, you can also write `{{color}}`, `{{dark}}` and `{{light}}`.
4. Delete the doll template layer.
5. Save it as **Plain SVG**, keeping the page at 300 × 600 (`width="300" height="600" viewBox="0 0 300 600"`). Stick to simple shapes and paths. Embedded pictures, text, filters and masks won't show up.

### 2. Put it in its folder

Give the file a short lowercase name with dashes, for example `tops/flower-hoodie.svg`.

### 3. Add it to `catalog.json`

Add an entry to the `"items"` list:

```json
{
  "id": "flower-hoodie",
  "name": "flower hoodie",
  "slot": "top",
  "file": "tops/flower-hoodie.svg",
  "bounds": [66, 154, 234, 320],
  "colors": ["pink", "purple", "mint", "yellow"]
}
```

- **id**: a unique name with no spaces.
- **name**: what the game says out loud ("Pink flower hoodie!").
- **slot**: from the table above.
- **bounds**: a box around the item as `[left, top, right, bottom]` on the 300 × 600 page. The game uses it for the item's button picture and for tapping the item on the doll. In Inkscape, the X, Y, W and H boxes show this: left = X, top = Y, right = X+W, bottom = Y+H.
- **colors**: names from the `"palette"` list at the top of the file. The first one is the starting color. To add a new color, add it to `"palette"` with a hex code, like `"lavender": "#C8A8F0"`.

**Hairstyles** need two files and go under `"hairStyles"`:

```json
{ "id": "bob-with-bangs", "name": "bob with bangs", "back": "hair/bob-with-bangs-back.svg", "front": "hair/bob-with-bangs-front.svg" }
```

The **back** file is drawn behind the head and body, so use it for long hair. The **front** file is drawn over the forehead, so use it for the fringe and any hair over the shoulders. Hair is colored with the stand-in colors too.

**Lip, eye shadow and lash styles** take one file each, under `"lipStyles"`, `"eyeShadowStyles"` or `"lashStyles"`:

```json
{ "id": "glitter-lips", "name": "Glitter lips", "file": "lips/glitter-lips.svg" }
```

**Backgrounds, things to place and face stickers** take one file each, under `"backgrounds"`, `"decorations"` or `"faceStickers"`. They use their own page sizes: backgrounds are 600 × 1000 (keep the floor around y = 780 and leave the middle open for the doll), things to place are 200 × 200, and face stickers are 100 × 100, centred on the page. Face stickers can use the stand-in colors, so she can pick the color.

```json
{ "id": "wedding-stage", "name": "Wedding stage", "file": "backgrounds/wedding-stage.svg" }
```

**Extra colors** for hair, eyes, eyebrows, lashes, eye shadow and lipstick go under `"colors"`, using the keys `hair`, `eye`, `brow`, `lash`, `shadow` and `lip`:

```json
"colors": { "lash": [ { "name": "glitter gold", "hex": "#E3B21E" } ] }
```

### 4. Raise the version number

Add 1 to `"version"` at the top of `catalog.json`. **The phone only downloads when this number goes up.**

### 5. Commit to `main`

When you commit, GitHub automatically checks the catalog (under the **Actions** tab, "Check catalog") and lists any mistakes. You can also run the check yourself with `python tools/check_catalog.py`.

The next time the game opens with internet, it says "New clothes arrived!" and the new things show up in their tabs. GitHub can take up to about 5 minutes to make a new commit available.

## Learning games

The game has these learning activities under the green games button:

- **Dress for the day**: the voice sets a challenge, like "Oh no, it's raining!", and she dresses the doll for it. The challenges come from this repository (`challenges`).
- **Good habits**: she puts the steps of a routine in order, like washing hands or getting ready for bed. The routines come from this repository (`habits`). Tidying the wardrobe is built into the game.
- **Tracing**: she traces capital letters and numbers with a glitter finger. Each letter says a word, like "A is for apple". The words come from this repository (`tracingWords`).
- **Listen and find**, **Memory match**, **Number shop** and **Spot the difference** are made up by the game from the items it has, so new items show up in them on their own.
- **Sticker book**: every star she earns counts. Reward items unlock at set numbers of stars and become stickers in her book.

Nobody can fail. A wrong pick only gets a gentle hint, and every finished challenge earns at least one star.

### Adding a "Dress for the day" challenge

Add an entry to the `"challenges"` list in `catalog.json`:

```json
{
  "id": "rainy-day",
  "icon": "rain",
  "weather": "rain",
  "say": "Oh no, it's raining! Help her stay dry.",
  "goals": [
    { "items": ["raincoat", "umbrella"], "hint": "Something to keep the rain off, like a raincoat or an umbrella!" },
    { "items": ["rain-boots", "boots"], "hint": "Boots for splashing in puddles!" }
  ],
  "cheer": "Hooray! Nice and dry!"
}
```

- **id**: a unique name with no spaces.
- **icon**: the picture on the challenge card. One of `rain`, `sun`, `snow`, `beach`, `school`, `birthday`, `party`, `wedding`, `moon`, `ballet`, `magic`, `hero`, `garden`, `color`, `star`, `heart`, `night`.
- **weather**: what moves behind the doll during the challenge. One of `rain`, `snow`, `sun`, `confetti`, `hearts`, `sparkle`, `night` or `none`.
- **say**: what the voice says to start the challenge. Tapping the card on screen says it again.
- **goals**: the things the outfit needs, one entry each. A goal is met when she wears any item that fits it. Each goal can use one or more of:
  - `items`: item ids, any one of which will do. These can be the game's own items (see the list below), items from `"items"` or reward items.
  - `slots`: any item of that kind, using the slot names from the table at the top (such as `"top"`, `"earrings"` or `"glasses"`).
  - `colors`: palette color names. On its own, any worn item in that color counts. With `slots` or `items`, the item must also be in that color, as in "red shoes": `{ "slots": ["shoes"], "colors": ["red"] }`.
- **hint**: said out loud if she taps the tick before that goal is met. The game also puts sparkles on the items that fit, so she can find them.
- **cheer**: said when she finishes.

Stars: 3 when every goal is met. If some are missing, the first tap on the tick gives the hints instead, and the second tap finishes anyway with 2 stars (some goals met) or 1 star (none). So she always earns something.

Raise `"version"` and commit, just like for a new item. The new challenge card appears the next time the game opens with internet.

**The game's own item ids**: `party`, `sundress`, `gown`, `tshirt`, `blouse`, `hoodie`, `skirt`, `jeans`, `shorts`, `sneakers`, `boots`, `partyshoes`, `crown`, `sunhat`, `beanie`, `bow`, `handbag`, `umbrella`, `wand`, `necklace`, `scarf`, `sunglasses`, `heartglasses`, `tutu`, `kameez`, `mermaid`, `rainbow`, `raincoat`, `frock`, `tiara`, `flowercrown`, `catears`, `balloon`, `teddy`, `icecream`, `bouquet`, `dupatta`, `starpendant`, `starglasses`, `roundglasses`, `fairywings`, `butterflywings`, `cape`.

### Adding a good habit

Add an entry to the `"habits"` list in `catalog.json`. She sees the steps as shuffled picture cards and taps them in order. A card tapped too early wiggles and the right one glows, and at the end the voice goes through all the steps with her. She earns 3 stars, or 2 if she needed help.

```json
{
  "id": "wash-hands",
  "icon": "clean_hands",
  "say": "Let's wash our hands!",
  "steps": [
    { "icon": "water_drop", "say": "Wet your hands with water." },
    { "icon": "soap", "say": "Put on some soap." },
    { "icon": "towel", "say": "Dry your hands with a towel." }
  ],
  "cheer": "Squeaky clean hands!"
}
```

- **icon** (for the habit and for each step) is one of: `clean_hands`, `water_drop`, `soap`, `bubbles`, `shower`, `towel`, `timer`, `drink`, `smile`, `sun`, `wash_face`, `clothes`, `breakfast`, `school_bag`, `bath`, `pajamas`, `book`, `bed`, `moon`, `food`, `toys`, `wave`, `star`, `heart`, `toothbrush`.
- **steps**: 2 to 6 steps work best on a phone, in the right order. Use a different picture for each step, so she can tell them apart.

### Changing the tracing words

`"tracingWords"` gives each letter its word, and optionally an item to show when she finishes tracing it:

```json
"tracingWords": {
  "D": { "word": "dress", "item": "party" },
  "K": { "word": "kite" }
}
```

Letters left out use the game's own words.

### Adding a reward item

A reward is an item she unlocks with stars. Draw it exactly like any other item, save it in `rewards/`, and add it to the `"rewards"` list (not `"items"`) with one extra field, `"stars"`:

```json
{
  "stars": 10,
  "id": "star-medal",
  "name": "star medal",
  "slot": "necklace",
  "file": "rewards/star-medal.svg",
  "bounds": [130, 146, 170, 246],
  "colors": ["red", "blue", "pink", "purple"]
}
```

Until she has that many stars, the item shows in its tab with a lock and a star badge, and as a gray sticker in her Sticker book. When she reaches it, the game cheers "New sticker!" and the item is hers. Stars come from challenges (1 to 3 each) and Listen and find (1 per item found, 5 per game), so space the rewards a few stars apart.

## Tips

- Look at an existing file in the same folder and copy how it's built. That's the quickest way to get the positions right.
- To draw both sides at once, such as two shoes or two earrings, draw the left one, duplicate it and flip it horizontally around x = 150.
- If an item has a slot this version of the game doesn't know yet, older copies of the game simply skip it.
