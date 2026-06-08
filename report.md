# Are Wisconsin and Nearby Midwest Winters Warmer Than 30 Years Ago? Evidence from 1996-2026

**Author:** Alina An  
**Course:** AAE 718 Data Science for Agricultural and Applied Economics  
**Term:** Summer 2026  
**GitHub repository:** <https://github.com/anxinyi22/Climate_Data_Project>

## Introduction

I became interested in this question after my first winter in Wisconsin. I am from Beijing, where winter snow happens, but my first Wisconsin winter still felt very different. Snow seemed to keep coming for months, and the snow on the ground did not melt quickly. That experience made me wonder whether recent winters here are unusually cold, or whether winters around Wisconsin used to be even colder about 30 years ago.

This project asks whether winters are warmer now than they were in the late 1990s across Wisconsin and nearby Midwest cities. I use winter seasons from 1996-1997 through 2025-2026, comparing Madison, Eau Claire, Green Bay, and Minneapolis. These cities are familiar Midwest places with long NOAA records, but they also represent different local winter climates: Madison is farther south, Eau Claire is colder and farther west, Green Bay is closer to Lake Michigan, and Minneapolis gives a nearby comparison outside Wisconsin.

This question also matters from an applied economics perspective. Warmer winters can reduce household heating demand, but they can also make snow recreation less reliable, increase freeze-thaw damage on roads, and change how local governments budget for winter maintenance. I do not try to prove a broad climate claim from four stations. Instead, I use station-level NOAA data to see whether the local pattern supports the idea that winters have become warmer over the last 30 years.

<div class="page-break"></div>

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

<div class="page-break"></div>

## Methods

The Python script downloads each NOAA station file, keeps only `TMAX`, `TMIN`, and `SNOW`, and filters the data to December, January, and February. For each valid day, the daily mean temperature is calculated as:

```text
daily mean temperature = (TMAX + TMIN) / 2
```

The script then summarizes the data by station and winter season. The main winter temperature measure is the mean of all daily mean temperatures in that winter. For snowfall, the measure is total winter snowfall in inches, with incomplete station-winters removed from the snowfall trend.

I use five figures to answer the question. The first figure shows winter average temperature trends for all four cities. The second compares the first 10 winters with the most recent 10 winters. The third shows snowfall trends by city. The fourth shows the distribution of daily winter temperatures using boxplots. The fifth creates a regional winter temperature anomaly by averaging the four station winter means and subtracting the 30-year regional mean. Together, these figures compare what winters looked like around 1996-1997 with what they look like closer to 2025-2026.

Linear trend lines are used as descriptive summaries. They should be read as a simple way to compare direction and size of change, not as a full statistical climate attribution model.

## Results

The figures below summarize the main patterns in the station data. I kept the interpretation after each figure so the graph and the main takeaway can be read together. I read the figures from both a climate perspective and an applied economics perspective: not only whether the weather is changing, but also what kinds of winter decisions might be affected.

<div class="figure-block">

**Figure 1. Winter average temperature trends**

<p align="center">
<img src="images/winter_temperature_trends.png" alt="Winter average temperature trends for all four cities" width="100%">
</p>

Figure 1 shows a modest warming pattern, but it is not the same at every station. Green Bay has the clearest increase, about 0.63 degrees F per decade, while Madison and Minneapolis have smaller positive trends. Eau Claire has a slight negative trend over this exact 30-winter period. The graph also shows why winter trends are hard to summarize with one number: warm winters such as 1997-1998 and 2023-2024 stand out, and several colder winters interrupt the overall pattern.

From an environmental economics angle, the station differences matter because the costs and benefits of warmer winters are local. A warmer winter in Madison could mean lower heating demand and fewer very cold commuting days. In Green Bay or Eau Claire, the same temperature change could also matter for snow cover, winter recreation, and road maintenance. I would not describe Figure 1 as a dramatic warming story at every station, but I do read it as evidence that winter conditions are shifting in a way that local households, cities, and businesses would notice. This also helped answer my original question: the recent winters I experienced may feel harsh, but the data do not suggest that the late 1990s were clearly milder across the whole group of stations.

</div>

<div class="figure-block">

**Figure 2. First 10 winters compared with the most recent 10 winters**

<p align="center">
<img src="images/first_vs_recent_10_winter_temperatures.png" alt="Comparison of winter temperatures between the first 10 winters and the most recent 10 winters" width="100%">
</p>

Figure 2 is useful because it compares two simple periods instead of fitting a line through every winter. This makes the recent-period change easier to read, but it is also more sensitive to which winters fall into each 10-year block. Green Bay is about 1.3 degrees F warmer in the most recent 10 winters than in the first 10 winters. Madison and Minneapolis are nearly flat by this measure, and Eau Claire is about 0.9 degrees F cooler.

This comparison helped me see why the answer is not as simple as "all winters are warmer now." A trend line uses every year, while this figure compares two endpoints in groups. The first decade includes the very warm 1997-1998 winter, which raises the early average. For an applied economics project, that matters because people often respond to recent experience rather than a full trend line. A household thinking about heating bills, or a city thinking about snow equipment, may compare recent winters with what they remember from earlier years. Figure 2 shows that those memories can differ by city.

</div>

<div class="figure-block">

**Figure 3. Winter snowfall trends**

<p align="center">
<img src="images/winter_snowfall_trends_by_city.png" alt="Winter snowfall trends by city" width="100%">
</p>

Figure 3 summarizes the estimated snowfall trend for each city, using only station-winters with enough valid snowfall observations. I used this layout because Eau Claire and Minneapolis have missing snowfall years, and a regular time-series plot leaves large gaps that are hard to read. The estimated changes are about -1.0 inches per decade in Madison, -2.1 inches per decade in Eau Claire, -0.8 inches per decade in Green Bay, and -0.7 inches per decade in Minneapolis. The negative direction fits the idea that warmer winters can reduce snowfall, but snowfall is not controlled by temperature alone. It also depends on storm tracks and available moisture.

The snowfall result is probably the most economically interesting part of the project, even though it is also the least clean statistically. Less reliable snowfall can affect ski areas, snowmobile trails, winter tourism, municipal snow removal budgets, and businesses that depend on winter recreation. At the same time, less snow can lower plowing costs in some years. I would treat this figure as suggestive rather than final because Eau Claire and Minneapolis have several missing snowfall winters. Still, the direction of the trend matches the broader concern that winter activities tied to snow may become harder to plan around.

</div>

<div class="figure-block">

**Figure 4. Daily winter temperature distributions**

<p align="center">
<img src="images/daily_winter_temperature_boxplots.png" alt="Distribution of daily winter temperatures using boxplots" width="100%">
</p>

Figure 4 shows how winter temperatures differ across the four stations on a day-to-day basis. Madison is generally warmer than Eau Claire and Minneapolis, while Green Bay sits closer to the middle of the group. The wide boxes and whiskers show that winter temperatures vary a lot even within the same city. The boxplots are helpful because they show the spread of daily conditions, not just the seasonal average.

This figure made me think more about thresholds. In winter, a small change around 32 degrees F can matter more than a small change at a colder temperature. A day near freezing can mean rain instead of snow, icy sidewalks, more pothole damage, or different driving conditions. From a policy and household perspective, the distribution matters because costs often happen around these thresholds. Average winter temperature is useful, but the day-to-day spread gives a better sense of how often people may face messy freeze-thaw conditions.

</div>

<div class="figure-block">

**Figure 5. Regional temperature anomaly trend**

<p align="center">
<img src="images/regional_temperature_anomaly_trend.png" alt="Regional Midwest winter temperature anomaly trend" width="100%">
</p>

Figure 5 averages the four stations into one regional winter measure, then compares each winter with the 30-year regional average. This reduces some local station noise and gives a clearer answer to the project question. Warmer-than-average winters appear in both the early and later parts of the sample, but the fitted regional trend is upward, and the warmest winter in the sample is 2023-2024.

I like this figure because it is closer to how an economist might think about a regional shock. Individual stations have noise, but the regional average gives one summary measure for the broader Upper Midwest area in this project. The warm anomaly in 2023-2024 is large enough that it would be noticeable in normal life, not just in the data. The regional result supports a cautious yes: winters in this station group have become somewhat warmer, even though the station-level changes are uneven.

</div>

## Discussion

The results suggest that winters in this small Midwest station group have become somewhat warmer, but the evidence is not uniform across every station and every comparison. The clearest support for warming comes from the regional anomaly trend and the Green Bay station. The first 10 versus most recent 10 winters comparison is more mixed, which shows why a single summary can be misleading.

Winter temperature is noisy over a 30-year period. A few extreme seasons can affect averages, especially when the analysis uses only four stations. The winter of 1997-1998 was unusually warm and falls in the first decade of the study period. The winter of 2023-2024 was also unusually warm and falls near the end. These kinds of winters are real parts of the climate record, but they make the trend line sensitive to the exact start and end dates.

The snowfall results point in the direction that many people might expect from warmer winters: less winter snowfall over time. Still, snowfall is harder to summarize than temperature because it depends on both precipitation and temperature. Warmer winters can reduce snowfall, but they can also increase moisture availability in some storms. Missing snowfall records at Eau Claire and Minneapolis also make the snow analysis less complete than the temperature analysis.

The main thing I take from the results is that the answer depends on how the question is summarized. The regional average and the Green Bay station point toward warmer winters. The first-versus-recent decade comparison is less clean. That does not make the warming signal meaningless, but it does show why I would be careful about making a strong claim from only four stations.

For environmental economics, this project is a reminder that climate change shows up through local margins. A one or two degree change may sound small, but it can affect heating demand, winter recreation, road salt use, timing of field work, and local government budgets. The benefits and damages are also not the same for everyone. Some households may save on heating costs in warmer winters, while businesses that depend on snow may face more uncertainty.

### Limitations and Future Work

This project uses only four stations, so it should not be treated as a full regional climate assessment. Local station effects may influence the results, including airport siting, instrument changes, land use around the station, and missing observations. The 30-year period is useful for a class project, but it is still sensitive to unusually warm or cold winters near the start or end of the sample.

The snowfall data needed the most judgment. I used an 85 percent daily completeness rule for each station-winter and dropped snowfall totals that did not meet that rule. This was better than filling missing snowfall values with zero, because a missing observation is not the same as no snow. It also means the snowfall figure is less complete than the temperature figures, especially for Eau Claire and Minneapolis.

Future work could include more stations across Wisconsin, Minnesota, Iowa, Illinois, and Michigan. It would also be useful to compare this 30-year window with a longer historical period, since some of these stations have temperature records going back much farther. For snow, future work could add snow depth or days with snow on the ground, which may better capture how winter feels to people than snowfall totals alone.

## Conclusion

The answer to the project question is yes, but with some caution. Across Madison, Eau Claire, Green Bay, and Minneapolis, the regional average winter temperature increased by about 0.20 degrees F per decade from winter 1996-1997 through winter 2025-2026. Green Bay showed the strongest station-level warming trend, while Madison and Minneapolis had smaller increases and Eau Claire showed a slight decline. Overall, I read the results as a modest regional warming signal with large year-to-year variability and clear local differences across cities.
