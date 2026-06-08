# Are Winters Becoming Warmer Across Wisconsin and Nearby Midwest Cities?

**Author:** Alina An  
**Course:** AAE 718 Data Science for Agricultural and Applied Economics  
**Term:** Summer 2026  
**GitHub repository:** <https://github.com/anxinyi22/Climate_Data_Project>

## Introduction

Winter weather is one of the clearest ways people notice climate variability in the Upper Midwest. A warmer winter can change road conditions, snow cover, energy use, outdoor recreation, and the timing of spring field work. Wisconsin also has a strong north-south and east-west climate gradient, so a single station does not describe the whole state very well. Madison, Eau Claire, and Green Bay each sit in different parts of Wisconsin, while Minneapolis provides a nearby comparison city just across the state line.

This project asks a direct question: are winters becoming warmer across Wisconsin and nearby Midwest cities? I focus on the 30 winter seasons from 1996-1997 through 2025-2026. This period is long enough to look for trends, but still short enough that individual warm and cold winters can matter. The goal is not to prove a broad climate claim from four stations. The goal is to use station-level NOAA data to see whether recent winters in this region show a warming pattern.

## Data

The data come from NOAA NCEI's Global Historical Climatology Network Daily dataset. I used the GHCN Daily station files linked through NOAA's climate data page. The repository uses four long-running airport or city stations:

| City | Station ID | Station name |
|---|---|---|
| Madison, WI | `USW00014837` | Madison Dane County Regional Airport |
| Eau Claire, WI | `USW00014991` | Chippewa Valley Regional Airport |
| Green Bay, WI | `USW00014898` | Green Bay |
| Minneapolis, MN | `USW00014922` | Minneapolis-St Paul International Airport |

The analysis period is winter 1996-1997 through winter 2025-2026. I define winter as December, January, and February. Each winter is labeled by the year containing January and February, so December 1996, January 1997, and February 1997 are grouped as winter 1997.

Daily maximum temperature (`TMAX`) and daily minimum temperature (`TMIN`) were used to calculate daily mean temperature. In the raw GHCN Daily files, temperature values are stored in tenths of degrees Celsius, so the script converts them to degrees Fahrenheit before calculating the daily mean. Snowfall (`SNOW`) is stored in millimeters and converted to inches. Snowfall totals are included only when at least 85 percent of winter days at a station have valid snowfall records.

Temperature coverage was very strong. All four stations had 30 winter seasons available. Madison, Eau Claire, and Green Bay had complete winter temperature records for the years analyzed. Minneapolis had one winter with slightly less than complete coverage, but its minimum temperature completeness was still about 98.9 percent. Snowfall data were also usable, although less complete: Madison and Green Bay had 30 valid snowfall winters, Minneapolis had 26, and Eau Claire had 24 after the 85 percent completeness filter.

## Methods

The Python script downloads each NOAA station file, keeps only `TMAX`, `TMIN`, and `SNOW`, and filters the data to December, January, and February. For each valid day, the daily mean temperature is calculated as:

```text
daily mean temperature = (TMAX + TMIN) / 2
```

The script then summarizes the data by station and winter season. The main winter temperature measure is the mean of all daily mean temperatures in that winter. For snowfall, the measure is total winter snowfall in inches, with incomplete station-winters removed from the snowfall trend.

I use five figures to answer the question. The first figure shows winter average temperature trends for all four cities. The second compares the first 10 winters with the most recent 10 winters. The third shows snowfall trends by city. The fourth shows the distribution of daily winter temperatures using boxplots. The fifth creates a regional winter temperature anomaly by averaging the four station winter means and subtracting the 30-year regional mean.

Linear trend lines are used as descriptive summaries. They should be read as a simple way to compare direction and size of change, not as a full statistical climate attribution model.

## Results

**Figure 1. Winter average temperature trends**

![Winter average temperature trends for all four cities](images/winter_temperature_trends.png)

Figure 1 shows a modest regional warming pattern, but it is not the same at every station. Green Bay has the clearest increase, about 0.63 degrees F per decade, while Madison and Minneapolis have smaller positive trends. Eau Claire has a slight negative trend over this exact 30-winter period. The graph also shows why winter trends are hard to summarize with one number: warm winters such as 1997-1998 and 2023-2024 stand out, and several colder winters interrupt the overall pattern.

**Figure 2. First 10 winters compared with the most recent 10 winters**

![Comparison of winter temperatures between the first 10 winters and the most recent 10 winters](images/first_vs_recent_10_winter_temperatures.png)

Figure 2 is useful because it compares two simple periods instead of fitting a line through every winter. This makes the recent-period change easier to read, but it is also more sensitive to which winters fall into each 10-year block. Green Bay is about 1.3 degrees F warmer in the most recent 10 winters than in the first 10 winters. Madison and Minneapolis are nearly flat by this measure, and Eau Claire is about 0.9 degrees F cooler. This differs from the trend-line view because the first decade includes the very warm 1997-1998 winter, which raises the early baseline.

**Figure 3. Winter snowfall trends**

![Winter snowfall trends by city](images/winter_snowfall_trends_by_city.png)

Figure 3 shows downward snowfall trends at all four stations. The estimated changes are about -1.0 inches per decade in Madison, -2.1 inches per decade in Eau Claire, -0.8 inches per decade in Green Bay, and -0.7 inches per decade in Minneapolis. These patterns fit the idea that warmer winters can reduce snowfall, but snowfall is not controlled by temperature alone. It also depends on storm tracks and available moisture. The snow results are less certain than the temperature results because Eau Claire and Minneapolis have several missing snowfall winters.

**Figure 4. Daily winter temperature distributions**

![Distribution of daily winter temperatures using boxplots](images/daily_winter_temperature_boxplots.png)

Figure 4 shows how winter temperatures differ across the four stations on a day-to-day basis. Madison is generally warmer than Eau Claire and Minneapolis, while Green Bay sits closer to the middle of the group. The wide boxes and whiskers show that winter temperatures vary a lot even within the same city. The boxplots are helpful because they show the spread of daily conditions, not just the seasonal average.

**Figure 5. Regional temperature anomaly trend**

![Regional Midwest winter temperature anomaly trend](images/regional_temperature_anomaly_trend.png)

Figure 5 averages the four stations into one regional winter measure, then compares each winter with the 30-year regional average. This reduces some local station noise and gives a clearer answer to the project question. Warmer-than-average winters appear in both the early and later parts of the sample, but the fitted regional trend is upward, and the warmest winter in the sample is 2023-2024. The regional result supports a cautious yes: winters in this station group have become somewhat warmer, even though the change is uneven across cities.

## Discussion

The results suggest that winters in this small Midwest station group have become somewhat warmer, but the evidence is not uniform across every station and every comparison. The clearest support for warming comes from the regional anomaly trend and the Green Bay station. The first 10 versus most recent 10 winters comparison is more mixed, which shows why a single summary can be misleading.

Winter temperature is noisy over a 30-year period. A few extreme seasons can affect averages, especially when the analysis uses only four stations. The winter of 1997-1998 was unusually warm and falls in the first decade of the study period. The winter of 2023-2024 was also unusually warm and falls near the end. These kinds of winters are real parts of the climate record, but they make the trend line sensitive to the exact start and end dates.

The snowfall results point in the direction that many people might expect from warmer winters: less winter snowfall over time. Still, snowfall is harder to summarize than temperature because it depends on both precipitation and temperature. Warmer winters can reduce snowfall, but they can also increase moisture availability in some storms. Missing snowfall records at Eau Claire and Minneapolis also make the snow analysis less complete than the temperature analysis.

### Limitations and Future Work

This project uses only four stations, so it should not be treated as a full regional climate assessment. Local station effects may influence the results, including airport siting, instrument changes, land use around the station, and missing observations. The 30-year period is useful for a class project, but it is still sensitive to unusually warm or cold winters near the start or end of the sample.

Future work could include more stations across Wisconsin, Minnesota, Iowa, Illinois, and Michigan. It would also be useful to compare this 30-year window with a longer historical period, since some of these stations have temperature records going back much farther. For snow, future work could add snow depth or days with snow on the ground, which may better capture how winter feels to people than snowfall totals alone.

## Conclusion

Across Madison, Eau Claire, Green Bay, and Minneapolis, the regional average winter temperature increased slightly from winter 1996-1997 through winter 2025-2026, by about 0.20 degrees F per decade. Green Bay showed the strongest station-level warming trend, while Madison and Minneapolis showed smaller increases and Eau Claire showed a slight decline over this exact window.

The answer to the project question is yes, but with some caution. The regional trend points toward warmer winters, and the warmest winter in the sample occurred near the end of the period. At the same time, individual stations and decade comparisons do not all move in the same direction. The most honest reading is that winters in this station group show a modest warming signal, with large year-to-year variability and local differences across cities.
