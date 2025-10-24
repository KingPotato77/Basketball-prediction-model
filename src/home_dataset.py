import pandas as pd
import numpy as np

df_stats = pd.read_csv(r'C:\Users\jesus\.vscode\InspiritAI\basketball_datasets\SeasonAverages.csv')
#df_games = pd.read_csv(r'C:\Users\jesus\.vscode\InspiritAI\basketball_datasets\RegSeason2.csv')
df_games = pd.read_csv(r'C:\Users\jesus\.vscode\InspiritAI\basketball_datasets\RegSeason2.csv')

nba_teams_1985 = ["Atlanta Hawks","Boston Celtics","Chicago Bulls","Cleveland Cavaliers","Dallas Mavericks","Denver Nuggets","Detroit Pistons",
                  "Golden State Warriors","Houston Rockets","Indiana Pacers","Los Angeles Clippers","Los Angeles Lakers","Milwaukee Bucks", "New Jersey Nets",
                  "New York Knicks","Seattle SuperSonics","Philadelphia 76ers","Phoenix Suns","Portland Trail Blazers",
                  "Sacramento Kings","San Antonio Spurs","Utah Jazz","Washington Bullets"]
nba_teams_1988 = ["Atlanta Hawks","Boston Celtics","Charlotte Hornets","Chicago Bulls","Cleveland Cavaliers","Dallas Mavericks","Denver Nuggets","Detroit Pistons",
                  "Golden State Warriors","Houston Rockets","Indiana Pacers","Los Angeles Clippers","Los Angeles Lakers","Miami Heat","Milwaukee Bucks", "New Jersey Nets",
                  "New York Knicks","Seattle SuperSonics","Philadelphia 76ers","Phoenix Suns","Portland Trail Blazers",
                  "Sacramento Kings","San Antonio Spurs","Utah Jazz","Washington Bullets"]
nba_teams_1989 = ["Atlanta Hawks","Boston Celtics","Charlotte Hornets","Chicago Bulls","Cleveland Cavaliers","Dallas Mavericks","Denver Nuggets","Detroit Pistons",
                  "Golden State Warriors","Houston Rockets","Indiana Pacers","Los Angeles Clippers","Los Angeles Lakers","Miami Heat","Milwaukee Bucks", "Minnesota Timberwolves","New Jersey Nets",
                  "New York Knicks","Orlando Magic","Seattle SuperSonics","Philadelphia 76ers","Phoenix Suns","Portland Trail Blazers",
                  "Sacramento Kings","San Antonio Spurs","Utah Jazz","Washington Bullets"]
nba_teams_1995 = ["Atlanta Hawks","Boston Celtics","Charlotte Hornets","Chicago Bulls","Cleveland Cavaliers","Dallas Mavericks","Denver Nuggets","Detroit Pistons",
                  "Golden State Warriors","Houston Rockets","Indiana Pacers","Los Angeles Clippers","Los Angeles Lakers","Miami Heat","Milwaukee Bucks", "Minnesota Timberwolves","New Jersey Nets",
                  "New York Knicks","Orlando Magic","Seattle SuperSonics","Philadelphia 76ers","Phoenix Suns","Portland Trail Blazers",
                  "Sacramento Kings","San Antonio Spurs","Toronto Raptors","Utah Jazz","Vancouver Grizzlies","Washington Bullets"]
nba_teams_1997 = ["Atlanta Hawks","Boston Celtics","Charlotte Hornets","Chicago Bulls","Cleveland Cavaliers","Dallas Mavericks","Denver Nuggets","Detroit Pistons",
                  "Golden State Warriors","Houston Rockets","Indiana Pacers","Los Angeles Clippers","Los Angeles Lakers","Miami Heat","Milwaukee Bucks", "Minnesota Timberwolves","New Jersey Nets",
                  "New York Knicks","Orlando Magic","Seattle SuperSonics","Philadelphia 76ers","Phoenix Suns","Portland Trail Blazers",
                  "Sacramento Kings","San Antonio Spurs","Toronto Raptors","Utah Jazz","Vancouver Grizzlies","Washington Wizards"]
nba_teams_2001 = ["Atlanta Hawks","Boston Celtics","Charlotte Hornets","Chicago Bulls","Cleveland Cavaliers","Dallas Mavericks","Denver Nuggets","Detroit Pistons",
                  "Golden State Warriors","Houston Rockets","Indiana Pacers","Los Angeles Clippers","Los Angeles Lakers","Memphis Grizzlies","Miami Heat","Milwaukee Bucks", "Minnesota Timberwolves","New Jersey Nets",
                  "New York Knicks","Orlando Magic","Seattle SuperSonics","Philadelphia 76ers","Phoenix Suns","Portland Trail Blazers",
                  "Sacramento Kings","San Antonio Spurs","Toronto Raptors","Utah Jazz","Washington Wizards"]
nba_teams_2002 = ["Atlanta Hawks","Boston Celtics","Chicago Bulls","Cleveland Cavaliers","Dallas Mavericks","Denver Nuggets","Detroit Pistons",
                  "Golden State Warriors","Houston Rockets","Indiana Pacers","Los Angeles Clippers","Los Angeles Lakers","Memphis Grizzlies","Miami Heat","Milwaukee Bucks", "Minnesota Timberwolves","New Jersey Nets",
                  "New Orleans Hornets","New York Knicks","Orlando Magic","Seattle SuperSonics","Philadelphia 76ers","Phoenix Suns","Portland Trail Blazers",
                  "Sacramento Kings","San Antonio Spurs","Toronto Raptors","Utah Jazz","Washington Wizards"]
nba_teams_2004 = ["Atlanta Hawks","Boston Celtics","Charlotte Bobcats","Chicago Bulls","Cleveland Cavaliers","Dallas Mavericks","Denver Nuggets","Detroit Pistons",
                  "Golden State Warriors","Houston Rockets","Indiana Pacers","Los Angeles Clippers","Los Angeles Lakers","Memphis Grizzlies","Miami Heat","Milwaukee Bucks", "Minnesota Timberwolves","New Jersey Nets",
                  "New Orleans Hornets","New York Knicks","Orlando Magic","Seattle SuperSonics","Philadelphia 76ers","Phoenix Suns","Portland Trail Blazers",
                  "Sacramento Kings","San Antonio Spurs","Toronto Raptors","Utah Jazz","Washington Wizards"]
nba_teams_2005 = ["Atlanta Hawks","Boston Celtics","Charlotte Bobcats","Chicago Bulls","Cleveland Cavaliers","Dallas Mavericks","Denver Nuggets","Detroit Pistons",
                  "Golden State Warriors","Houston Rockets","Indiana Pacers","Los Angeles Clippers","Los Angeles Lakers","Memphis Grizzlies","Miami Heat","Milwaukee Bucks", "Minnesota Timberwolves","New Jersey Nets",
                  "New Orleans/Oklahoma City Hornets","New York Knicks","Orlando Magic","Seattle SuperSonics","Philadelphia 76ers","Phoenix Suns","Portland Trail Blazers",
                  "Sacramento Kings","San Antonio Spurs","Toronto Raptors","Utah Jazz","Washington Wizards"]
nba_teams_2007 = ["Atlanta Hawks","Boston Celtics","Charlotte Bobcats","Chicago Bulls","Cleveland Cavaliers","Dallas Mavericks","Denver Nuggets","Detroit Pistons",
                  "Golden State Warriors","Houston Rockets","Indiana Pacers","Los Angeles Clippers","Los Angeles Lakers","Memphis Grizzlies","Miami Heat","Milwaukee Bucks", "Minnesota Timberwolves","New Jersey Nets",
                  "New Orleans Hornets","New York Knicks","Orlando Magic","Seattle SuperSonics","Philadelphia 76ers","Phoenix Suns","Portland Trail Blazers",
                  "Sacramento Kings","San Antonio Spurs","Toronto Raptors","Utah Jazz","Washington Wizards"]
nba_teams_2008 = ["Atlanta Hawks","Boston Celtics","Charlotte Bobcats","Chicago Bulls","Cleveland Cavaliers","Dallas Mavericks","Denver Nuggets","Detroit Pistons",
                  "Golden State Warriors","Houston Rockets","Indiana Pacers","Los Angeles Clippers","Los Angeles Lakers","Memphis Grizzlies","Miami Heat","Milwaukee Bucks", "Minnesota Timberwolves","New Jersey Nets",
                  "New Orleans Hornets","New York Knicks","Oklahoma City Thunder","Orlando Magic","Philadelphia 76ers","Phoenix Suns","Portland Trail Blazers",
                  "Sacramento Kings","San Antonio Spurs","Toronto Raptors","Utah Jazz","Washington Wizards"]
nba_teams_2013 = ["Atlanta Hawks","Boston Celtics","Brooklyn Nets","Charlotte Bobcats","Chicago Bulls","Cleveland Cavaliers","Dallas Mavericks","Denver Nuggets","Detroit Pistons",
                  "Golden State Warriors","Houston Rockets","Indiana Pacers","Los Angeles Clippers","Los Angeles Lakers","Memphis Grizzlies","Miami Heat","Milwaukee Bucks", "Minnesota Timberwolves",
                  "New Orleans Pelicans","New York Knicks","Oklahoma City Thunder","Orlando Magic","Philadelphia 76ers","Phoenix Suns","Portland Trail Blazers",
                  "Sacramento Kings","San Antonio Spurs","Toronto Raptors","Utah Jazz","Washington Wizards"]
nba_teams_modern = ["Atlanta Hawks","Boston Celtics","Brooklyn Nets","Charlotte Hornets","Chicago Bulls","Cleveland Cavaliers","Dallas Mavericks","Denver Nuggets","Detroit Pistons",
                  "Golden State Warriors","Houston Rockets","Indiana Pacers","Los Angeles Clippers","Los Angeles Lakers","Memphis Grizzlies","Miami Heat","Milwaukee Bucks","Minnesota Timberwolves",
                  "New Orleans Pelicans","New York Knicks","Oklahoma City Thunder","Orlando Magic","Philadelphia 76ers","Phoenix Suns","Portland Trail Blazers",
                  "Sacramento Kings","San Antonio Spurs","Toronto Raptors","Utah Jazz","Washington Wizards"]

season_games_index = [[0, 942], [943, 1885], [1886, 2910], [2911, 4017], [4018, 5124], [5125, 6231], [6232, 7338], [7339, 8445], [8446, 9551]
                      , [9552, 10740], [10741, 11929], [11930, 13118], [13119, 13843], [13844, 15032], [15033, 16221], [16222, 17410]
                      , [17411, 18599], [18600, 19788], [19789, 21018], [21019, 22248], [22249, 23478], [23479, 24708], [24709, 25938]
                      , [25939, 27168], [27169, 28398], [28399, 29388], [29389, 30618] 
                      , [30619, 31848], [31849, 33078], [33079, 34308], [34309, 35538], [35539, 36768], [36769, 37827], [37828, 38907], [38908, 40137], [40138, 41367]] #modern games

#Makes the dictionary with all columns from which df is made
        
def dic_make(home, team_list, season):
    if home == 0:
        stats_list = ["Wins","fgm_home","fga_home","fg_pct_home","fg3m_home","fg3a_home","ftm_home","fta_home","ft_pct_home","oreb_home","dreb_home","reb_home","ast_home","stl_home","blk_home",
                      "tov_home","pf_home","pts_home","plus_minus_home"]
    else:
        stats_list = ["Wins","fgm_away","fga_away","fg_pct_away","fg3m_away","fg3a_away","ftm_away","fta_away","ft_pct_away","oreb_away","dreb_away","reb_away","ast_away","stl_away","blk_away",
                      "tov_away","pf_away","pts_away","plus_minus_away"]
        
    dic = {team:0 for team in team_list}

    for i in range(1056):
        if df_stats['Season'][i] == season:
            for team in team_list:
                if team == df_stats["Teams"][i]:
                    team_stats = []
                    for stat in stats_list:
                        team_stats.append(df_stats[stat][i])
                    dic[team] = team_stats

    return dic

#HOME

dataframe_home = pd.DataFrame()

def add_home_stats(team_list, csv_indexes, season_name):
    x = dic_make(0, team_list, season_name)

    df_season_stats_home = pd.DataFrame.from_dict(data=x, orient="index", columns=["Wins","fgm_home","fga_home","fg_pct_home","fg3m_home","fg3a_home","ftm_home","fta_home","ft_pct_home","oreb_home",
                                                                                "dreb_home","reb_home","ast_home","stl_home","blk_home","tov_home","pf_home","pts_home","plus_minus_home"])
    data_to_add_home = pd.DataFrame(columns=["Wins","fgm_home","fga_home","fg_pct_home","fg3m_home","fg3a_home","ftm_home","fta_home","ft_pct_home","oreb_home","dreb_home","reb_home","ast_home",
                                        "stl_home","blk_home","tov_home","pf_home","pts_home","plus_minus_home"])

    for i in range(csv_indexes[0], csv_indexes[1]+1):
    #for i in range(0, len(df_games)):
        for team in team_list:
            if team == df_games["team_name_home"][i]:
                data_to_add_home.loc[len(data_to_add_home)] = df_season_stats_home.loc[team]

    return data_to_add_home


#Keep in mind putting in season x here will give the games for season x+1 with their respective stats

#dataframe_home = pd.concat([dataframe_home, add_home_stats(nba_teams_1985, season_games_index[0], '1985-1986')])
#dataframe_home = pd.concat([dataframe_home, add_home_stats(nba_teams_1985, season_games_index[1], '1986-1987')])
#dataframe_home = pd.concat([dataframe_home, add_home_stats(nba_teams_1988, didnt use this - season_games_index[2], '1988-1989')])

dataframe_home = pd.concat([dataframe_home, add_home_stats(nba_teams_modern, season_games_index[28], '2014-2015')])
dataframe_home = pd.concat([dataframe_home, add_home_stats(nba_teams_modern, season_games_index[29], '2015-2016')])
dataframe_home = pd.concat([dataframe_home, add_home_stats(nba_teams_modern, season_games_index[30], '2016-2017')])
dataframe_home = pd.concat([dataframe_home, add_home_stats(nba_teams_modern, season_games_index[31], '2017-2018')])
dataframe_home = pd.concat([dataframe_home, add_home_stats(nba_teams_modern, season_games_index[32], '2018-2019')])
dataframe_home = pd.concat([dataframe_home, add_home_stats(nba_teams_modern, season_games_index[33], '2019-2020')])
dataframe_home = pd.concat([dataframe_home, add_home_stats(nba_teams_modern, season_games_index[34], '2020-2021')])
dataframe_home = pd.concat([dataframe_home, add_home_stats(nba_teams_modern, season_games_index[35], '2021-2022')])


dataframe_home.to_csv(r'C:\Users\jesus\.vscode\InspiritAI\basketball_datasets\h.csv', index=False)

#df_gamehome = pd.read_csv(r'C:\Users\jesus\.vscode\InspiritAI\basketball_datasets\gamehome.csv')
#df_first_two_home_stats = pd.read_csv(r'C:\Users\jesus\.vscode\InspiritAI\basketball_datasets\h.csv')
#df_first_two_home_games = df_gamehome.head(1886)
#df_first_two_home = df_first_two_home_games.join(df_first_two_home_stats)
#df_first_two_home.to_csv(r'C:\Users\jesus\.vscode\InspiritAI\basketball_datasets\model.csv', index=False)