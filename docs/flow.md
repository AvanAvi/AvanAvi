# Flow

1. The workflow runs every 12 hours, on each push to `main`, and by hand.
2. The snake action writes its two SVG files to `dist/`.
3. `art.build` reads the public repositories, recent commits and contribution calendar, then adds the room, the numbers panel and one card per entry in `art/projects.json`.
4. The last step replaces the `output` branch with `dist/`. The README loads its images from there.

An API error stops the job before step 4, so the previous images stay online.
