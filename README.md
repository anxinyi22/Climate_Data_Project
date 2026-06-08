# Are Winters Becoming Warmer Across Wisconsin and Nearby Midwest Cities?

GitHub repository: <https://github.com/anxinyi22/Climate_Data_Project>

## Project Description

This project examines whether winter temperatures have become warmer across four Wisconsin and nearby Midwest weather stations over the last 30 winter seasons. The analysis uses daily maximum and minimum temperatures to calculate daily mean winter temperature for Madison, Eau Claire, Green Bay, and Minneapolis from winter 1996-1997 through winter 2025-2026.

Winter is defined as December, January, and February. A winter is labeled by the year in which January and February occur, so winter 1996-1997 is labeled `1997`.

The project also includes a snowfall analysis because NOAA snowfall data were available for these stations. Snowfall totals are only used for a station-winter when at least 85% of winter days have valid snowfall records.

## Data Source

Data come from NOAA NCEI's Global Historical Climatology Network Daily dataset:

- NOAA climate data links: <https://www.ncei.noaa.gov/resources/weather-climate-links>
- GHCN Daily station files: <https://www.ncei.noaa.gov/pub/data/ghcn/daily/all/>

Stations used:

| City | Station ID | Station name |
|---|---|---|
| Madison, WI | `USW00014837` | Madison Dane County Regional Airport |
| Eau Claire, WI | `USW00014991` | Chippewa Valley Regional Airport |
| Green Bay, WI | `USW00014898` | Green Bay |
| Minneapolis, MN | `USW00014922` | Minneapolis-St Paul International Airport |

## Repository Structure

```text
Climate_Data_Project/
├── data/
├── images/
├── climate_analysis.py
├── README.md
├── report.md
├── requirements.txt
└── .gitignore
```

## How to Run

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Run the analysis:

```bash
python climate_analysis.py
```

The script downloads NOAA GHCN Daily station data, filters to winter months, creates summary CSV files in `data/`, and saves figures in `images/`.

## Brief Summary of Findings

Across the four-station regional average, winter temperature increased by about 0.20 degrees F per decade from 1996-1997 through 2025-2026. Green Bay showed the clearest station-level warming trend at about 0.63 degrees F per decade. Madison and Minneapolis showed small positive trends, while Eau Claire showed a slight negative trend over this 30-winter sample.

The first 10 winters and most recent 10 winters comparison was mixed. Green Bay was about 1.3 degrees F warmer in the most recent 10 winters, but Madison, Eau Claire, and Minneapolis were roughly flat or slightly cooler by this measure. Snowfall trends were negative at all four stations, although Eau Claire and Minneapolis had some incomplete snowfall winters, so those snowfall results should be read more cautiously than the temperature results.
