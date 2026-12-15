# Aves de Porto Alegre

A one-page guide to the birds of Porto Alegre, Brazil (`birds-porto-alegre.html`), commonest first. Each
species has a card with a sticker illustration, sounds with spectrograms, and how often it is reported on
eBird through the year.

## Files

| Path | What it is |
|---|---|
| `birds-porto-alegre.html` | The page |
| `birds-porto-alegre-data.js` | The species list: names, rarity, sticker, sounds |
| `birds-porto-alegre-ebird.js` | eBird weekly presence, built by `scripts/bird-ebird-barchart.py` |
| `images/birds-porto-alegre/` | Sound spectrograms, built by `scripts/bird-spectrograms.py` |
| `images/bird-stickers/` | Redrawn stickers that replace bad huashu-bird-sticker ones (see its `README.md` and `GUIDELINES.md`) |
| `scripts/bird-sticker-redraw.py` | Redraws a sticker with the OpenAI Images API (key in `.env`, never committed) |
| `scripts/bird-sticker-before-after.py` | Builds `images/bird-stickers/before-after.jpg` |
| `bird-stickers-data.js`, `sticker-collage.js` | Copies from [inat](https://github.com/glauberramos/inat): the huashu sticker index and the matcher the tests use |
| `styles.css`, `dark-mode.css`, `dark-mode.js`, `favicon.ico` | Copies of the inat site's shared styles |

Every other bird's sticker comes from [huashu-bird-sticker](https://github.com/alchaincyf/huashu-bird-sticker)
(CC BY 4.0) via jsDelivr, pinned to one commit.

## Develop

```sh
npm install
npm test               # data, sticker and redraw checks
npm run lint
npm run format:check
python3 -m http.server # then open http://localhost:8000/birds-porto-alegre.html
```
