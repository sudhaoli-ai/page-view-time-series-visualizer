from calendar import month_abbr, month_name
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


df = pd.read_csv(
    Path(__file__).with_name("fcc-forum-pageviews.csv"),
    parse_dates=["date"],
    index_col="date",
).sort_index()
lower, upper = df["value"].quantile([0.025, 0.975])
df = df.loc[df["value"].between(lower, upper)]


def draw_line_plot():
    df_line = df.copy()
    fig, ax = plt.subplots(figsize=(14, 4.5), layout="constrained")
    ax.plot(df_line.index, df_line["value"], color="firebrick", linewidth=1)
    ax.set(
        title="Daily freeCodeCamp Forum Page Views 5/2016-12/2019",
        xlabel="Date",
        ylabel="Page Views",
    )

    # Save image and return fig (don't change this part)
    fig.savefig('line_plot.png')
    return fig


def draw_bar_plot():
    df_bar = df.copy()
    monthly_means = df_bar.pivot_table(
        values="value",
        index=df_bar.index.year,
        columns=df_bar.index.month,
        aggfunc="mean",
    ).reindex(columns=range(1, 13))
    monthly_means.columns = month_name[1:]

    fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
    monthly_means.plot.bar(
        ax=ax, rot=0, width=0.84, color=sns.color_palette("Paired", 12)
    )
    ax.set(xlabel="Years", ylabel="Average Page Views")
    ax.legend(title="Months", loc="upper left", ncols=2)

    # Save image and return fig (don't change this part)
    fig.savefig('bar_plot.png')
    return fig


def draw_box_plot():
    df_box = df.copy().reset_index()
    df_box["year"] = df_box["date"].dt.year
    df_box["month"] = df_box["date"].dt.strftime("%b")
    fig, (ax_year, ax_month) = plt.subplots(1, 2, figsize=(15, 5.5), layout="constrained")

    sns.boxplot(
        data=df_box, x="year", y="value", hue="year", palette="deep",
        dodge=False, legend=False, fliersize=3, ax=ax_year,
    )
    sns.boxplot(
        data=df_box, x="month", y="value", order=month_abbr[1:], hue="month",
        hue_order=month_abbr[1:], palette="husl", dodge=False, legend=False,
        fliersize=3, ax=ax_month,
    )
    ax_year.set(title="Year-wise Box Plot (Trend)", xlabel="Year", ylabel="Page Views")
    ax_month.set(title="Month-wise Box Plot (Seasonality)", xlabel="Month", ylabel="Page Views")
    for ax in (ax_year, ax_month):
        ax.set_yticks(range(0, 200_001, 20_000))
        ax.set_ylim(0, 200_000)

    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    return fig
