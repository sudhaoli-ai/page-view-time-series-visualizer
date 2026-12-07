# Page View Time Series Visualizer

This project charts daily freeCodeCamp forum traffic from May 9, 2016 through December 3, 2019. It keeps days between the 2.5th and 97.5th percentiles of page views across the full dataset. Each chart uses its own copy of the resulting 1,238 days.

## Daily page views

![Daily freeCodeCamp forum page views from May 2016 through December 2019](line_plot.png)

## Monthly averages by year

Each bar shows the average for the retained days in that month. December 2019 covers only the beginning of the month.

![Average daily page views grouped by year and month](bar_plot.png)

## Yearly trend and monthly seasonality

The left panel compares daily traffic across years. The right panel pools the retained days by calendar month across years.

![Side-by-side box plots of daily page views by year and by calendar month](box_plot.png)

## Run the project

With Python 3.12, run the following commands in the project folder to regenerate the figures and run the tests.

```sh
python -m pip install -r requirements.txt
python main.py
```

The data and tests come from the [freeCodeCamp starter project](https://github.com/freeCodeCamp/boilerplate-page-view-time-series-visualizer).
