# Profile repository

`README.md` is the GitHub profile page. The images in it are drawn by the Python package `art/`.

- Build locally: `python3 -m art.build --data cached.json --out dist`. Without `--data` it reads the API and needs `GITHUB_TOKEN`.
- Standard library only, 2-space indentation, type prefix on every variable name (`s_`, `i_`, `f_`, `b_`, `l_`, `d_`, `obj_`), classes only.
- Project cards and lamps come from `art/projects.json`. Change the matching alt text and link in `README.md` too.
- Never name the employer, the work site or a location.
- Update `docs/flow.md` and `docs/decisions.md` in the same change as the code.
