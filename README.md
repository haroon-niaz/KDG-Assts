# Dress Up Fun: items

This repository holds the clothes, accessories and face styles for the **Dress Up Fun** game. Each time the game opens with internet, it checks this repository. If there's something new, it downloads it **once** and saves it on the phone. After that, everything works with no internet.

You only need a new APK when the game itself gets a new feature, such as a new tab or a new kind of item. New dresses, tops, earrings, hairstyles and the like only need to be added here.

## Folders

| Folder | What goes in it | `slot` in catalog.json |
|---|---|---|
| `dresses/` | Dresses and one-piece outfits | `dress` |
| `tops/` | T-shirts, sweaters, jackets | `top` |
| `bottoms/` | Skirts, trousers, shorts | `bottom` |
| `shoes/` | Shoes and boots (both feet in one file) | `shoes` |
| `hats/` | Hats, crowns, headbands, hair bows | `hat` |
| `bags/` | Anything held in a hand: bags, toys, wands | `bag` |
| `jewels/` | Necklaces, scarves, dupattas | `necklace` |
| `earrings/` | Earrings (both ears in one file) | `earrings` |
| `glasses/` | Glasses and sunglasses | `glasses` |
| `wings/` | Wings and capes (drawn behind the doll) | `wings` |
| `hair/` | Hairstyles: a `-back.svg` and a `-front.svg` file | listed under `hairStyles` |
| `lips/` | Lip styles | listed under `lipStyles` |
| `eyeshadow/` | Eye shadow styles | listed under `eyeShadowStyles` |
| `lashes/` | Eyelash styles | listed under `lashStyles` |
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

**Extra colors** for hair, eyes, eyebrows, lashes, eye shadow and lipstick go under `"colors"`, using the keys `hair`, `eye`, `brow`, `lash`, `shadow` and `lip`:

```json
"colors": { "lash": [ { "name": "glitter gold", "hex": "#E3B21E" } ] }
```

### 4. Raise the version number

Add 1 to `"version"` at the top of `catalog.json`. **The phone only downloads when this number goes up.**

### 5. Commit to `main`

When you commit, GitHub automatically checks the catalog (under the **Actions** tab, "Check catalog") and lists any mistakes. You can also run the check yourself with `python tools/check_catalog.py`.

The next time the game opens with internet, it says "New clothes arrived!" and the new things show up in their tabs. GitHub can take up to about 5 minutes to make a new commit available.

## Tips

- Look at an existing file in the same folder and copy how it's built. That's the quickest way to get the positions right.
- To draw both sides at once, such as two shoes or two earrings, draw the left one, duplicate it and flip it horizontally around x = 150.
- If an item has a slot this version of the game doesn't know yet, older copies of the game simply skip it.
