from .helper_function import retrieve_data, list_helper, grader
import pandas as pd
import requests
from bs4 import BeautifulSoup
import time

# Scrapes basketball-reference for their per game datasets
# and returns a dictionary of DataFrames
def per_game_dataset(start_year, end_year):
    datasets = {}
    for year in range(start_year, end_year + 1):
        nba_dataset = retrieve_data(f"https://www.basketball-reference.com/leagues/NBA_{year}_per_game.html")
        datasets[year] = nba_dataset
        time.sleep(3.5)
    return datasets

# Scrapes basketball-reference for their totals datasets 
# and returns a dictionary of DataFrames
def totals_dataset(start_year, end_year):
    datasets = {}
    for year in range(start_year, end_year + 1):
        nba_dataset = retrieve_data(f"https://www.basketball-reference.com/leagues/NBA_{year}_totals.html")
        datasets[year] = nba_dataset
        time.sleep(3.5)
    return datasets

# Scrapes basketball-reference for their advanced datasets
# and returns a dictionary of DataFrames
def advanced_dataset(start_year, end_year):
    datasets = {}
    for year in range(start_year, end_year + 1):
        nba_dataset = retrieve_data(f"https://www.basketball-reference.com/leagues/NBA_{year}_advanced.html")
        datasets[year] = nba_dataset
        time.sleep(3.5)
    return datasets

# Scrapes basketball-reference for their play-by-play datasets
# and returns a dictionary of DataFrames
def play_by_play_dataset(start_year, end_year):
    datasets = {}
    for year in range(start_year, end_year + 1):
        nba_dataset = retrieve_data(f"https://www.basketball-reference.com/leagues/NBA_{year}_play-by-play.html")
        datasets[year] = nba_dataset
        time.sleep(3.5)
    return datasets

# Scrapes basketball-reference for their adjusted shooting datasets
# and returns a dictionary of DataFrames
def adj_shooting_dataset(start_year, end_year):
    datasets = {}
    for year in range(start_year, end_year + 1):
        nba_dataset = retrieve_data(f"https://www.basketball-reference.com/leagues/NBA_{year}_adj_shooting.html")
        datasets[year] = nba_dataset
        time.sleep(3.5)
    return datasets

# Filtering the dataset based on position
def focus_position(df, position=""):
    if position != "":
        player_mask = (
            df["pos"] == position
        )
        df_first = df.loc[player_mask].copy()
        df_clean = df_first.drop_duplicates(subset=["name_display"], keep="first")
    else: 
        df_clean = df.drop_duplicates(subset=["name_display"], keep="first").copy()
    
    return df_clean


# Generates a new DataFrame based on what columns you want
def column_filter(df, *args):
    df_new = df[list(args)].copy()
    return df_new

# Creates DataFrames of players based on our grading variables,
# Can filter by position if desired
def player_grading_df(start_year, end_year, position=""):
    per_game_dfs = per_game_dataset(start_year, end_year)
    advanced_dfs = advanced_dataset(start_year, end_year)
    pbp_dfs = play_by_play_dataset(start_year, end_year)

    grading_dfs = {}
    for year in range(start_year, end_year + 1):
        per_game_df = per_game_dfs[year]
        advanced_df = advanced_dfs[year]
        pbp_df = pbp_dfs[year]

        nba_per_game_filter = column_filter(
            per_game_df, "name_display", "pos", "pts_per_g", "ast_per_g",
            "trb_per_g", "stl_per_g", "blk_per_g", "tov_per_g"
        ).drop_duplicates(subset=["name_display"], keep="first")

        nba_ts = column_filter(
            advanced_df, "name_display", "pos", "ts_pct"
        ).drop_duplicates(subset=["name_display"], keep="first")

        nba_plus_minus = column_filter(
            pbp_df, "name_display", "pos", "plus_minus_net"
        ).drop_duplicates(subset=["name_display"], keep="first")

        first_combine = pd.merge(nba_per_game_filter, nba_ts, on=["name_display", "pos"], how="left")
        final_combine = pd.merge(first_combine, nba_plus_minus, on=["name_display", "pos"], how="left")
        grading_dfs[year] = focus_position(final_combine, position)

    return grading_dfs

# Creates a DataFrame of the best point guard based on the metrics,
# Can filter by position
def player_scores(start_year, end_year, position=""):
    grading_dfs = player_grading_df(start_year, end_year, position)
    best_pgs_df = pd.DataFrame(list_helper(grading_dfs))
    return best_pgs_df

