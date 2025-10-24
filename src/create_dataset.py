import pandas as pd
import numpy as np
import os

df = pd.read_csv(r'C:\Users\jesus\.vscode\InspiritAI\basketball_datasets\RegSeason.csv')

#print(np.shape(df))
#first_season_games = 942

season_games_index = [[0,942],[943,1885],[1886,2828],[2829,3853],[3854,4960],[4961,6067],[6068,7174,],[7175,8281,],[8282,9388],[9389,10494],[10495,11683],[11684,12872],[12873,14061],[14062,14786]
                      ,[14787,15975],[15976,17164],[17165,18353],[18354, 19542],[19543,20731],[20732,21961],[21962,23191],[23192,24421],[24422,25651],[25652,26881],[26882,28111],[28112,29341]
                      ,[29342,30331],[30332,31561],[31562,32791],[32792,34021],[34022,35251],[35252,36481],[36482,37711],[37712,38770],[38771,39850],[39851,41080,],[41081,42310]]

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

#In game.csv, clippers name changed to "LA Clippers" in 2015-2016 season. Changed it to Los Angeles Clippers in game.csv and RegSeasonGame.csv

stats_home = ["fgm_home","fga_home","fg_pct_home","fg3m_home","fg3a_home","ftm_home","fta_home","ft_pct_home","oreb_home","dreb_home","reb_home","ast_home","stl_home","blk_home","tov_home","pf_home","pts_home","plus_minus_home"]
stats_away = ["fgm_away","fga_away","fg_pct_away","fg3m_away","fg3a_away","ftm_away","fta_away","ft_pct_away","oreb_away","dreb_away","reb_away","ast_away","stl_away","blk_away","tov_away","pf_away","pts_away","plus_minus_away"]

DataFrame = pd.DataFrame()

def season_stats(team_list, csv_indexes, season):
    records = {team:0 for team in team_list}

    for i in range(csv_indexes[0], csv_indexes[1]+1):
        for team in team_list:
            if team == df['team_name_home'][i]:
                if df['wl_home'][i] == 'W':
                    records[team] += 1
            elif team == df['team_name_away'][i]:
                if df['wl_away'][i] == 'W':
                    records[team] += 1

    dataframe_dictionary = {"Season":season,"Teams":team_list, "Wins":[item for item in records.values()], 
                            "fgm_home":0.0,"fga_home":0.0,"fg_pct_home":0.0,"fg3m_home":0.0,"fg3a_home":0.0,"ftm_home":0.0,"fta_home":0.0,"ft_pct_home":0.0,"oreb_home":0.0,"dreb_home":0.0,"reb_home":0.0,"ast_home":0.0,
                            "stl_home":0.0,"blk_home":0.0,"tov_home":0.0,"pf_home":0.0,"pts_home":0.0,"plus_minus_home":0.0,"fgm_away":0.0,"fga_away":0.0,"fg_pct_away":0.0,"fg3m_away":0.0,"fg3a_away":0.0,"ftm_away":0.0,
                            "fta_away":0.0,"ft_pct_away":0.0,"oreb_away":0.0,"dreb_away":0.0,"reb_away":0.0,"ast_away":0.0,"stl_away":0.0,"blk_away":0.0,"tov_away":0.0,"pf_away":0.0,"pts_away":0.0,"plus_minus_away":0.0}

    test_df = pd.DataFrame.from_dict(data=dataframe_dictionary)
    #print(test_df)
    def add_data(dataframe):
        for i in range(csv_indexes[0], csv_indexes[1]+1):
            for team in team_list:
                team_index = team_list.index(team)
                if team == df['team_name_home'][i]:
                    for stat in stats_home:
                        dataframe.loc[team_index, stat] += df.loc[i, stat] # round(__ / 41, 2)
                elif team == df['team_name_away'][i]:
                    for stat in stats_away:
                        dataframe.loc[team_index, stat] += df.loc[i, stat]

        for stat in stats_home+stats_away:
            test_df[stat] = round(test_df[stat] / 41, 2)

    add_data(test_df)

    return test_df

DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_1985, season_games_index[0], "1985-1986"))])
DataFrame= pd.concat([DataFrame, (season_stats(nba_teams_1985, season_games_index[1], "1986-1987"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_1985, season_games_index[2], "1987-1988"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_1988, season_games_index[3], "1988-1989"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_1989, season_games_index[4], "1989-1990"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_1989, season_games_index[5], "1990-1991"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_1989, season_games_index[6], "1991-1992"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_1989, season_games_index[7], "1992-1993"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_1989, season_games_index[8], "1993-1994"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_1989, season_games_index[9], "1994-1995"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_1995, season_games_index[10], "1995-1996"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_1995, season_games_index[11], "1996-1997"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_1997, season_games_index[12], "1997-1998"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_1997, season_games_index[13], "1998-1999"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_1997, season_games_index[14], "1999-2000"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_1997, season_games_index[15], "2000-2001"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_2001, season_games_index[16], "2001-2002"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_2002, season_games_index[17], "2002-2003"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_2002, season_games_index[18], "2003-2004"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_2004, season_games_index[19], "2004-2005"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_2005, season_games_index[20], "2005-2006"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_2005, season_games_index[21], "2006-2007"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_2007, season_games_index[22], "2007-2008"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_2008, season_games_index[23], "2008-2009"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_2008, season_games_index[24], "2009-2010"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_2008, season_games_index[25], "2010-2011"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_2008, season_games_index[26], "2011-2012"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_2013, season_games_index[27], "2013-2014"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_modern, season_games_index[28], "2014-2015"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_modern, season_games_index[29], "2015-2016"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_modern, season_games_index[30], "2016-2017"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_modern, season_games_index[31], "2017-2018"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_modern, season_games_index[32], "2018-2019"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_modern, season_games_index[33], "2019-2020"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_modern, season_games_index[34], "2020-2021"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_modern, season_games_index[35], "2021-2022"))])
DataFrame = pd.concat([DataFrame, (season_stats(nba_teams_modern, season_games_index[36], "2022-2023"))])

DataFrame.to_csv(r'C:\Users\jesus\.vscode\InspiritAI\basketball_datasets\fix.csv', index=False)