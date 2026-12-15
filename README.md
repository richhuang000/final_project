# NBA Player Stats & Grading Package

A Python package for acquiring, cleaning, and evaluating NBA player statistics from [Basketball-Reference](https://www.basketball-reference.com/). This package automates multi-season data scraping (per-game, totals, advanced, play-by-play, and adjusted shooting) and computes a custom composite player score to rank top performers by season and position.

## Project Links
* **Project Website & Technical Report:** [Add your GitHub Pages URL here]
* **Interactive Streamlit App:** [Add your Streamlit App URL here]
* **Data Dictionary & Datasets:** [Link to your `data/` folder or dataset URL]

---

## Installation

This project uses [`uv`](https://docs.astral.sh/uv/) for dependency management. Ensure uv and python are both up to date. Use the latest version of python available, but 3.14 will suffice for this package.

```bash
uv self update
uv python install 3.14
```

### Install as a package (from GitHub)
```bash
uv add "git+https://github.com/richhuang000/final_project"

```

### Local Development Setup

Clone the repository and sync the environment using `uv.lock`:

```bash
git clone https://github.com/richhuang000/final_project.git
cd final_project
uv sync
```

*(On Windows inside OneDrive-synced folders, use `uv sync --link-mode=copy`.)*

## Quick Start

Run the full scraping, merging, and grading pipeline for a range of seasons and filter by position (e.g., `"PG"` for point guards):

```python
from basketball_analysis import player_scores

# Scrape 2023–2024 seasons and rank the top Point Guard each year
top_pgs = player_scores(start_year=2023, end_year=2024, position="PG")
print(top_pgs)
```

You can also use the cleaning and filtering utilities on your own DataFrames:

```python
from basketball_analysis import focus_position, column_filter, grader

from basketball_analysis import *

# Filter to point guards and remove multi-team duplicate rows
per_game_dfs = per_game_dataset(2026, 2026)
per_game_df = per_game_dfs[2026]
pg_df = focus_position(per_game_df, position="PG").head()

# Select specific columns
subset_df = column_filter(pg_df, "name_display", "pos", "pts_per_g", "ast_per_g").head()
```

## Package Functions

| Function | Purpose |
| :--- | :--- |
| `player_scores(start_year, end_year, position="")` | Runs the full pipeline and returns a DataFrame of the top-scoring player per season. |
| `player_grading_df(start_year, end_year, position="")` | Scrapes and merges Per-Game, Advanced, and Play-by-Play tables into season grading DataFrames. |
| `per_game_dataset(start_year, end_year)` | Scrapes Basketball-Reference per-game stats for the given year range. |
| `totals_dataset(start_year, end_year)` | Scrapes season totals stats. |
| `advanced_dataset(start_year, end_year)` | Scrapes advanced stats (including `ts_pct`). |
| `play_by_play_dataset(start_year, end_year)` | Scrapes play-by-play stats (including `plus_minus_net`). |
| `adj_shooting_dataset(start_year, end_year)` | Scrapes adjusted shooting stats. |
| `focus_position(df, position="")` | Filters by position (optional) and deduplicates traded players (`keep="first"`). |
| `column_filter(df, *args)` | Returns a copy of `df` containing only the specified columns. |
| `grader(df)` | Converts stat columns to numeric, computes the composite score, and sorts descending. |
| `retrieve_data(url)` | Low-level scraper that parses a Basketball-Reference stats table into a DataFrame. |

## Scoring Formula

The `grader()` function evaluates players using a weighted composite score that standardizes True Shooting Percentage (`ts_pct`) via z-score within each season:

$$
\text{Score} = 1.5(\text{PTS}) + 2(\text{AST}) + z(\text{TS\%}) - 3(\text{TOV}) + \text{STL} + 2(\text{BLK}) + \text{REB} + 0.5(\text{Net +/-})
$$

## Data Source & Rate Limiting

- All statistics are scraped from [Basketball-Reference](https://www.basketball-reference.com/).
- Each scraping function includes a built-in 3.5-second delay (`time.sleep(3.5)`) between requests to respect site rate limits. Scraping large year ranges (e.g., 2000–2026 across 3 tables) will take several minutes.

## Authors

Rich Huang ([rhuang00@byu.edu](mailto:rhuang00@byu.edu))
Henri Ly ([henrily@byu.edu](mailto:henrily@byu.edu))
