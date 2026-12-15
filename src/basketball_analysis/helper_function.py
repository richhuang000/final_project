import pandas as pd
import requests
from bs4 import BeautifulSoup

# Scrape data from basketball-reference.com
def retrieve_data(url):
    r = requests.get(url)
    r.encoding = "utf-8"
    soup = BeautifulSoup(r.text, "html.parser")
    table = soup.find("table", id="pbp_stats")
    if not table:
        table = soup.find("table", class_="stats_table")
    stat_table = table.find_all("td")
    rows = []
    row = {}
    for stat in stat_table:
        key = stat.get("data-stat")
        if stat.get_text(strip=True) == "League Average":
            break
        if not key:
            continue
        if key == "name_display" and row != {}:
            rows.append(row)
            row = {}
        row[key] = stat.get_text(strip=True)
    if row and row.get("name_display") != "League Average":
            rows.append(row)
    nba_data = pd.DataFrame(rows)
    return nba_data


# Creates a list of players and their metrics 
# to be converted into a DataFrame
def list_helper(grading_dfs):
    best_players = []
    for year, df in grading_dfs.items():
        top_row = grader(df).iloc[0]
        best_players.append({
            "year": year,
            "player": top_row["name_display"],
            "score": top_row["score"]
        })
    return best_players
    
# Creates a "score" column to the filtered DataFrame 
# and returns the player and his score
def grader(df):
    df = df.copy()
    cols = ["pts_per_g", "plus_minus_net", "ast_per_g", "ts_pct", "tov_per_g", "stl_per_g", "blk_per_g", "trb_per_g"]
    for col in cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["score"] = (
        1.5 * df["pts_per_g"]
        + 2 * df["ast_per_g"]
        + (df["ts_pct"] - df["ts_pct"].mean())/df["ts_pct"].std()
        - 3 * df["tov_per_g"]
        + df["stl_per_g"]
        + 2 * df["blk_per_g"]
        + df["trb_per_g"]
        + 0.5* df["plus_minus_net"]
    )
    df_clean = df[["name_display", "score"]].sort_values(by="score", ascending=False)
    return df_clean