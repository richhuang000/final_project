from .helper_function import retrieve_data, list_helper
import pandas as pd
import requests
from bs4 import BeautifulSoup
import time

def per_game_dataset(start_year, end_year):
    for year in range(start_year,end_year+1):
        nba_dataset = retrieve_data(f"https://www.basketball-reference.com/leagues/NBA_{year}_per_game.html")
        globals()[f"nba_{year}_per_game"] = nba_dataset
        time.sleep(3.5)

def totals_dataset(start_year, end_year):
    for year in range(start_year, end_year+1):
        nba_dataset = retrieve_data(f"https://www.basketball-reference.com/leagues/NBA_{year}_totals.html")
        globals()[f"nba_{year}_totals"] = nba_dataset
        time.sleep(3.5)

def advanced_dataset(start_year, end_year):
    for year in range(start_year, end_year+1):
        nba_dataset = retrieve_data(f"https://www.basketball-reference.com/leagues/NBA_{year}_advanced.html")
        globals()[f"nba_{year}_advanced"] = nba_dataset
        time.sleep(3.5)

def play_by_play_dataset(start_year, end_year):
    for year in range(start_year, end_year+1):
        nba_dataset = retrieve_data(f"https://www.basketball-reference.com/leagues/NBA_{year}_play-by-play.html")
        globals()[f"nba_{year}_play-by-play"] = nba_dataset
        time.sleep(3.5)

def adj_shooting_dataset(start_year, end_year):
    for year in range(start_year, end_year+1):
        nba_dataset = retrieve_data(f"https://www.basketball-reference.com/leagues/NBA_{year}_adj_shooting.html")
        globals()[f"nba_{year}_adj_shooting"] = nba_dataset
        time.sleep(3.5)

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
# Creates DataFrames for our grading metrics
# Creates DataFrames of players based on our grading variables,
# Can filter by position if desired
def player_grading_df(start_year, end_year, position=""):
    per_game_dataset(start_year,end_year)
    advanced_dataset(start_year,end_year)
    play_by_play_dataset(start_year,end_year)
    for year in range(start_year,end_year+1):
        per_game_df = globals()[f"nba_{year}_per_game"]
        advanced_df = globals()[f"nba_{year}_advanced"]
        pbp_df = globals()[f"nba_{year}_play-by-play"]
        nba_per_game_filter = column_filter(per_game_df, "name_display", "pos", "pts_per_g", "ast_per_g", "trb_per_g", "stl_per_g", "blk_per_g", "tov_per_g").drop_duplicates(subset=["name_display"], keep="first")
        nba_ts = column_filter(advanced_df, "name_display", "pos", "ts_pct").drop_duplicates(subset=["name_display"], keep="first")
        nba_plus_minus = column_filter(pbp_df, "name_display", "pos", "plus_minus_net").drop_duplicates(subset=["name_display"], keep="first")
        first_combine = pd.merge(nba_per_game_filter, nba_ts, on=["name_display", "pos"], how="left")
        final_combine = pd.merge(first_combine, nba_plus_minus, on=["name_display", "pos"], how="left")
        nba_clean = focus_position(final_combine, position)
        globals()[f"nba_{year}_grading_metrics"] = nba_clean

# Creates a DataFrame of the best point guard based on the metrics,
# Can filter by position
# Creates a DataFrame of the best point guard based on the metrics,
# Can filter by position
def player_scores(start_year, end_year, position=""):
    player_grading_df(start_year, end_year, position)
    best_pgs_df = pd.DataFrame(list_helper(start_year, end_year))
    return best_pgs_df