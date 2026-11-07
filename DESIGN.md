# Profile assets and maintenance

The profile uses native GitHub Markdown for identity, introduction, headings, and current focus. Original SVGs provide the illustration, information cards, technology badges, section icons, and linked buttons. All artwork is local and self-contained.

## Update

Edit text and link destinations in `README.md`. Edit card labels, colors, or artwork in `scripts/generate_assets.py`, then regenerate with Python 3:

```bash
python3 scripts/generate_assets.py
```

The generator uses the standard library and resolves paths relative to itself. Commit regenerated assets alongside changes to the generator.

## Themes and mobile layout

There are 35 SVG assets: 16 light/dark pairs and three compact mobile cards. Desktop cards are 116px high; below 600px viewport width, compact cards are 94px high with unchanged text sizes.

Picture elements select theme variants. The compact cards use a width-only source and internal SVG palette rules that follow the embedding color scheme, including an explicitly selected GitHub theme. Native text follows GitHub's theme. Cards and buttons wrap on narrow screens; badges retain readable labels.

Meaningful images have descriptive alternative text; decorative images have empty alternative text. Navigation uses real links. No image service, tracking script, external font, or statistic widget is required.
