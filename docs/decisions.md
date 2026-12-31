# Decisions

- **Own generator, no hosted cards.** Third-party card services go down or rate-limit. The cost is code to maintain here.
- **Images on the `output` branch.** `main` gets no bot commits. The images can be up to 12 hours old, plus GitHub's image cache.
- **Bitmap font as paths.** GitHub loads no web fonts inside an SVG. The card body text uses the system monospace font, so it varies a little by device.
- **No stars or current streak.** Most work is private, so both would understate it. The numbers shown are still public data only.
- **Square-root scale on the weekly bars.** One busy week would flatten the rest. The panel says so.
- **Text in images also lives in alt text.** Screen readers and scrapers can read the project descriptions.
