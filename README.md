<p align="center"><img src="logo.svg" width="128" alt="flower-planner"></p>

# flower-planner

A map of Belgrade drawn as flowers. Each of the 17 city municipalities is its own flower that follows the district outline.
Petals run from blue to pink by air quality, the flowers sway in the real outdoor wind,
and a grid of glass tiles sits on top.

**Live: https://heydokshin.github.io/flower-planner/**

## Run locally

Open `index.html` in a browser, or start a local server:

```bash
python3 -m http.server 8765
```

## Structure

- `index.html`: the finished page in a single file.
- `src/template.html`: page source; `src/data.js`: district outlines and a fallback data snapshot.
- `build.py`: builds `index.html` from the sources with `python3 build.py`.

## Data

- Air quality (PM2.5, European AQI) and wind come from [Open-Meteo](https://open-meteo.com) on a 0.1° grid over the city, refreshed every hour. This is model data, not sensor readings.
- District outlines © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors.

## Controls

- Hover or touch a tile to see its district, air quality index and wind.
- Scroll, or use the small / medium / large switch, to change the grid size.
- Press G to see the flowers without glass.
