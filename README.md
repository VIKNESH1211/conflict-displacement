# When conflict rises, how many flee, where do they go, and how soon?

Interactive visualisation of conflict deaths and people fleeing abroad, 1989-2025.

Viknesh Selvaganesan, 25375245. CS7DS4 / CSU44065 Data Visualization, Assignment 3.

![Screenshot](screenshot.png)

Open `index.html` in a desktop browser. It is self-contained.

## Rebuild
1. Get `GEDEvent_v26_1.csv` (UCDP GED 26.1, https://ucdp.uu.se/downloads/) and put it in `data/`.
2. `npm install`
3. `python3 build.py` (needs pandas and numpy) writes `index.html`.

## Data
- UCDP Georeferenced Event Dataset 26.1
- UNHCR Refugee Data Finder via the `refugees` R package 2026.6.1, CC BY 4.0 (`data/unhcr_LICENSE.md`)
- Map: Natural Earth (world-atlas)
