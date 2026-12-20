# Dated searches (2026-12-20)

These scripts produced `../avail.json`. They drive headless Chromium.

- `absearch.py`: Airbnb search around each park, 8+ bedrooms, Jan 16-18 and Jan 16-19. Routes each result to its park with OSRM.
- `abdetail.py`: details and photos for the chosen Airbnb houses.
- `vsearch.py`: the same search on VRBO. VRBO shows a human check to new headless browsers. Open a visible Chromium with `--user-data-dir=/tmp/trip/vrbo-prof` on a VRBO search page once, then the headless runs reuse that profile.

Working files go to `/tmp/trip/`. `avail.json` was assembled by hand from their output.
