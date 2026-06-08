from pathlib import Path
from urllib.request import urlopen
import calendar

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


DATA_DIR = Path("data")
IMAGE_DIR = Path("images")
START_DATE = "1996-12-01"
END_DATE = "2026-02-28"
FIRST_WINTER = 1997
LAST_WINTER = 2026
BASE_URL = "https://www.ncei.noaa.gov/pub/data/ghcn/daily/all"

STATIONS = {
    "Madison, WI": "USW00014837",
    "Eau Claire, WI": "USW00014991",
    "Green Bay, WI": "USW00014898",
    "Minneapolis, MN": "USW00014922",
}

STATION_DETAILS = {
    "USW00014837": {
        "city": "Madison, WI",
        "station_name": "Madison Dane County Regional Airport",
        "latitude": 43.1406,
        "longitude": -89.3453,
    },
    "USW00014991": {
        "city": "Eau Claire, WI",
        "station_name": "Chippewa Valley Regional Airport",
        "latitude": 44.8667,
        "longitude": -91.4881,
    },
    "USW00014898": {
        "city": "Green Bay, WI",
        "station_name": "Green Bay",
        "latitude": 44.4986,
        "longitude": -88.1111,
    },
    "USW00014922": {
        "city": "Minneapolis, MN",
        "station_name": "Minneapolis-St Paul International Airport",
        "latitude": 44.8853,
        "longitude": -93.2314,
    },
}

CITY_ORDER = list(STATIONS.keys())
COLORS = {
    "Madison, WI": "#1f77b4",
    "Eau Claire, WI": "#2ca02c",
    "Green Bay, WI": "#d62728",
    "Minneapolis, MN": "#9467bd",
}


def get_noaa_station_data(city, station_id):
    url = f"{BASE_URL}/{station_id}.dly"
    rows = []
    with urlopen(url, timeout=60) as response:
        lines = response.read().decode("utf-8").splitlines()

    for line in lines:
        year = int(line[11:15])
        month = int(line[15:17])
        element = line[17:21]

        if element not in ["TMAX", "TMIN", "SNOW"]:
            continue
        if year < 1996 or year > 2026:
            continue
        if month not in [1, 2, 12]:
            continue

        days_in_month = calendar.monthrange(year, month)[1]
        for day in range(1, days_in_month + 1):
            start = 21 + (day - 1) * 8
            raw_value = int(line[start : start + 5])
            quality_flag = line[start + 6 : start + 7].strip()

            value = np.nan
            if raw_value != -9999 and not quality_flag:
                if element in ["TMAX", "TMIN"]:
                    value = (raw_value / 10) * 9 / 5 + 32
                else:
                    value = raw_value / 25.4

            rows.append(
                {
                    "date": pd.Timestamp(year=year, month=month, day=day),
                    "element": element,
                    "value": value,
                }
            )

    df = pd.DataFrame(rows)
    df = df.pivot_table(index="date", columns="element", values="value", aggfunc="first").reset_index()
    df["city"] = city
    df["station_id"] = station_id
    df["source_url"] = url
    return df


def prepare_daily_data():
    DATA_DIR.mkdir(exist_ok=True)
    IMAGE_DIR.mkdir(exist_ok=True)

    frames = []
    for city, station_id in STATIONS.items():
        print(f"Downloading {city} ({station_id})", flush=True)
        frames.append(get_noaa_station_data(city, station_id))

    daily = pd.concat(frames, ignore_index=True)
    daily["date"] = pd.to_datetime(daily["date"])

    for col in ["TMAX", "TMIN", "SNOW"]:
        if col not in daily.columns:
            daily[col] = np.nan
        daily[col] = pd.to_numeric(daily[col], errors="coerce")

    daily["month"] = daily["date"].dt.month
    daily = daily[daily["month"].isin([12, 1, 2])].copy()
    daily["winter"] = np.where(daily["month"] == 12, daily["date"].dt.year + 1, daily["date"].dt.year)
    daily = daily[(daily["winter"] >= FIRST_WINTER) & (daily["winter"] <= LAST_WINTER)].copy()
    daily["snow_in"] = daily["SNOW"]
    daily["has_temp"] = daily["TMAX"].notna() & daily["TMIN"].notna()
    daily["has_snow"] = daily["SNOW"].notna()
    daily["daily_mean_temp_f"] = np.where(daily["has_temp"], (daily["TMAX"] + daily["TMIN"]) / 2, np.nan)

    keep_cols = [
        "date",
        "winter",
        "city",
        "station_id",
        "TMAX",
        "TMIN",
        "daily_mean_temp_f",
        "snow_in",
        "has_temp",
        "has_snow",
        "source_url",
    ]
    daily = daily[keep_cols].sort_values(["city", "date"])
    daily.to_csv(DATA_DIR / "noaa_daily_winter_weather.csv", index=False)
    return daily


def summarize_winter_data(daily):
    summary = (
        daily.groupby(["winter", "city", "station_id"], as_index=False)
        .agg(
            avg_temp_f=("daily_mean_temp_f", "mean"),
            temp_valid_days=("has_temp", "sum"),
            total_days=("date", "count"),
            snowfall_in=("snow_in", "sum"),
            snow_valid_days=("has_snow", "sum"),
            days_above_freezing=("daily_mean_temp_f", lambda x: (x > 32).sum()),
            days_above_40=("daily_mean_temp_f", lambda x: (x > 40).sum()),
        )
    )
    summary["temp_completeness"] = summary["temp_valid_days"] / summary["total_days"]
    summary["snow_completeness"] = summary["snow_valid_days"] / summary["total_days"]
    summary.loc[summary["snow_completeness"] < 0.85, "snowfall_in"] = np.nan
    summary["city"] = pd.Categorical(summary["city"], CITY_ORDER, ordered=True)
    summary = summary.sort_values(["city", "winter"])
    summary.to_csv(DATA_DIR / "winter_station_summary.csv", index=False)

    regional = (
        summary.groupby("winter", as_index=False)
        .agg(regional_avg_temp_f=("avg_temp_f", "mean"), stations_used=("city", "count"))
        .sort_values("winter")
    )
    regional["regional_temp_anomaly_f"] = regional["regional_avg_temp_f"] - regional["regional_avg_temp_f"].mean()
    regional.to_csv(DATA_DIR / "regional_winter_summary.csv", index=False)

    metadata = pd.DataFrame(
        [{"station_id": station_id, **details} for station_id, details in STATION_DETAILS.items()]
    )
    metadata.to_csv(DATA_DIR / "station_metadata.csv", index=False)
    return summary, regional


def trend_line(x, y):
    valid = pd.DataFrame({"x": x, "y": y}).dropna()
    slope, intercept = np.polyfit(valid["x"], valid["y"], 1)
    fitted = slope * np.asarray(x) + intercept
    return slope, fitted


def save_winter_temperature_trends(summary):
    fig, ax = plt.subplots(figsize=(10, 4.5))
    for city in CITY_ORDER:
        city_data = summary[summary["city"] == city]
        ax.plot(
            city_data["winter"],
            city_data["avg_temp_f"],
            marker="o",
            linewidth=1.6,
            markersize=4,
            label=city,
            color=COLORS[city],
        )
        slope, fitted = trend_line(city_data["winter"], city_data["avg_temp_f"])
        ax.plot(city_data["winter"], fitted, linestyle="--", linewidth=1.4, color=COLORS[city], alpha=0.85)
    ax.set_title("Winter Average Temperature Trends, 1996-1997 to 2025-2026")
    ax.set_xlabel("Winter season ending year")
    ax.set_ylabel("Average winter temperature (F)")
    ax.grid(alpha=0.25)
    ax.legend(ncol=2, frameon=False)
    fig.tight_layout()
    fig.savefig(IMAGE_DIR / "winter_temperature_trends.png", dpi=300)
    plt.close(fig)


def save_first_recent_comparison(summary):
    first = summary[summary["winter"].between(FIRST_WINTER, FIRST_WINTER + 9)]
    recent = summary[summary["winter"].between(LAST_WINTER - 9, LAST_WINTER)]
    compare = pd.concat(
        [
            first.groupby("city", observed=True)["avg_temp_f"].mean().rename("First 10 winters"),
            recent.groupby("city", observed=True)["avg_temp_f"].mean().rename("Most recent 10 winters"),
        ],
        axis=1,
    ).loc[CITY_ORDER]

    x = np.arange(len(compare.index))
    width = 0.36
    fig, ax = plt.subplots(figsize=(9, 4.6))
    ax.bar(x - width / 2, compare["First 10 winters"], width, label="1996-1997 to 2005-2006", color="#4c78a8")
    ax.bar(x + width / 2, compare["Most recent 10 winters"], width, label="2016-2017 to 2025-2026", color="#f58518")

    for i, city in enumerate(compare.index):
        diff = compare.loc[city, "Most recent 10 winters"] - compare.loc[city, "First 10 winters"]
        ax.text(i, max(compare.loc[city]) + 0.4, f"+{diff:.1f} F" if diff >= 0 else f"{diff:.1f} F", ha="center")

    ax.set_title("Average Winter Temperature: First 10 Winters vs Most Recent 10 Winters")
    ax.set_ylabel("Average winter temperature (F)")
    ax.set_xticks(x)
    ax.set_xticklabels(compare.index, rotation=15, ha="right")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(IMAGE_DIR / "first_vs_recent_10_winter_temperatures.png", dpi=300)
    plt.close(fig)


def save_snowfall_trends(summary):
    rows = []
    for city in CITY_ORDER:
        city_data = summary[(summary["city"] == city) & summary["snowfall_in"].notna()]
        slope, _ = trend_line(city_data["winter"], city_data["snowfall_in"])
        rows.append(
            {
                "city": city,
                "trend": slope * 10,
                "valid_winters": city_data["winter"].nunique(),
                "mean_snowfall": city_data["snowfall_in"].mean(),
            }
        )

    snow_trends = pd.DataFrame(rows)
    y_pos = np.arange(len(snow_trends))
    colors = [COLORS[city] for city in snow_trends["city"]]

    fig, ax = plt.subplots(figsize=(9.2, 4.8))
    ax.barh(y_pos, snow_trends["trend"], color=colors, alpha=0.85, height=0.58)
    ax.axvline(0, color="#222222", linewidth=1)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(snow_trends["city"])
    ax.invert_yaxis()
    ax.set_title("Estimated Winter Snowfall Trend by City")
    ax.set_xlabel("Snowfall trend (inches per decade)")
    ax.grid(axis="x", alpha=0.25)

    min_x = snow_trends["trend"].min()
    ax.set_xlim(min_x - 0.7, 0.9)
    for i, row in snow_trends.iterrows():
        ax.text(row["trend"] - 0.08, i, f"{row['trend']:.1f}", ha="right", va="center", fontsize=10)
        ax.text(
            0.08,
            i,
            f"n={int(row['valid_winters'])}; mean={row['mean_snowfall']:.1f} in.",
            ha="left",
            va="center",
            fontsize=9,
            color="#333333",
        )

    fig.text(
        0.01,
        0.01,
        "Snowfall totals use station-winters with at least 85% valid daily SNOW observations.",
        fontsize=9,
        color="#444444",
    )
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(IMAGE_DIR / "winter_snowfall_trends_by_city.png", dpi=300, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


def save_daily_temperature_boxplots(daily):
    plot_data = [
        daily.loc[(daily["city"] == city) & daily["daily_mean_temp_f"].notna(), "daily_mean_temp_f"]
        for city in CITY_ORDER
    ]
    fig, ax = plt.subplots(figsize=(9, 4.6))
    box = ax.boxplot(plot_data, patch_artist=True, tick_labels=CITY_ORDER, showfliers=False)
    for patch, city in zip(box["boxes"], CITY_ORDER):
        patch.set_facecolor(COLORS[city])
        patch.set_alpha(0.65)
    ax.axhline(32, color="#333333", linestyle="--", linewidth=1, label="32 F")
    ax.set_title("Distribution of Daily Winter Mean Temperatures")
    ax.set_ylabel("Daily mean temperature (F)")
    ax.tick_params(axis="x", rotation=15)
    ax.grid(axis="y", alpha=0.25)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(IMAGE_DIR / "daily_winter_temperature_boxplots.png", dpi=300)
    plt.close(fig)


def save_regional_anomaly_trend(regional):
    fig, ax = plt.subplots(figsize=(10, 4.5))
    colors = np.where(regional["regional_temp_anomaly_f"] >= 0, "#d62728", "#1f77b4")
    ax.bar(regional["winter"], regional["regional_temp_anomaly_f"], color=colors, alpha=0.75)
    slope, fitted = trend_line(regional["winter"], regional["regional_temp_anomaly_f"])
    ax.plot(regional["winter"], fitted, color="#222222", linewidth=2, label=f"Trend: {slope * 10:.2f} F per decade")
    ax.axhline(0, color="#222222", linewidth=1)
    ax.set_title("Regional Midwest Winter Temperature Anomaly Trend")
    ax.set_xlabel("Winter season ending year")
    ax.set_ylabel("Temperature anomaly (F)")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(IMAGE_DIR / "regional_temperature_anomaly_trend.png", dpi=300)
    plt.close(fig)


def save_results_table(summary, regional):
    rows = []
    first = summary[summary["winter"].between(FIRST_WINTER, FIRST_WINTER + 9)]
    recent = summary[summary["winter"].between(LAST_WINTER - 9, LAST_WINTER)]

    for city in CITY_ORDER:
        city_data = summary[summary["city"] == city]
        temp_slope, _ = trend_line(city_data["winter"], city_data["avg_temp_f"])
        snow_slope, _ = trend_line(city_data["winter"], city_data["snowfall_in"])
        first_temp = first[first["city"] == city]["avg_temp_f"].mean()
        recent_temp = recent[recent["city"] == city]["avg_temp_f"].mean()
        rows.append(
            {
                "city": city,
                "station_id": STATIONS[city],
                "winters_analyzed": city_data["winter"].nunique(),
                "mean_temp_f": city_data["avg_temp_f"].mean(),
                "temp_trend_f_per_decade": temp_slope * 10,
                "first_10_winter_mean_f": first_temp,
                "recent_10_winter_mean_f": recent_temp,
                "recent_minus_first_f": recent_temp - first_temp,
                "mean_snowfall_in": city_data["snowfall_in"].mean(),
                "snowfall_trend_in_per_decade": snow_slope * 10,
                "min_temp_completeness": city_data["temp_completeness"].min(),
                "min_snow_completeness": city_data["snow_completeness"].min(),
            }
        )

    regional_slope, _ = trend_line(regional["winter"], regional["regional_avg_temp_f"])
    results = pd.DataFrame(rows)
    results["regional_temp_trend_f_per_decade"] = regional_slope * 10
    results.to_csv(DATA_DIR / "analysis_results.csv", index=False)
    return results


def make_figures(daily, summary, regional):
    save_winter_temperature_trends(summary)
    save_first_recent_comparison(summary)
    save_snowfall_trends(summary)
    save_daily_temperature_boxplots(daily)
    save_regional_anomaly_trend(regional)


def main():
    daily = prepare_daily_data()
    summary, regional = summarize_winter_data(daily)
    make_figures(daily, summary, regional)
    results = save_results_table(summary, regional)

    station_count = daily["station_id"].nunique()
    winter_count = summary["winter"].nunique()
    figure_count = len(list(IMAGE_DIR.glob("*.png")))
    print(f"Downloaded NOAA daily records: {len(daily):,}")
    print(f"Stations used: {station_count}")
    print(f"Winters analyzed: {winter_count}")
    print(f"Figures generated: {figure_count}")
    print(results[["city", "temp_trend_f_per_decade", "recent_minus_first_f", "snowfall_trend_in_per_decade"]])


if __name__ == "__main__":
    main()
