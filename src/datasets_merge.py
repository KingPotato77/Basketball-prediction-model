import pandas as pd
import numpy as np

dataframe = pd.DataFrame()

home_stats = ["Wins","fgm_home","fga_home","fg_pct_home","fg3m_home","fg3a_home","ftm_home","fta_home","ft_pct_home","oreb_home","dreb_home","reb_home","ast_home",
                                        "stl_home","blk_home","tov_home","pf_home","pts_home","plus_minus_home"]
away_stats = ["Wins","fgm_away","fga_away","fg_pct_away","fg3m_away","fg3a_away","ftm_away","fta_away","ft_pct_away","oreb_away","dreb_away","reb_away","ast_away","stl_away","blk_away",
                      "tov_away","pf_away","pts_away","plus_minus_away"]

df_first_two_home = pd.read_csv(r'C:\Users\jesus\.vscode\InspiritAI\basketball_datasets\storagehome.csv')
df_first_two_away = pd.read_csv(r'C:\Users\jesus\.vscode\InspiritAI\basketball_datasets\storageaway.csv')

#new_stats_columns = [str(i) for i in range(len(home_stats)+len(away_stats))]
new_stats_columns = ['team_name_home', 'team_name_away', 'wins_home'] + [home_stats[i] for i in range(1,len(home_stats))] + ['wins_away'] + [away_stats[i] for i in range(1,len(away_stats))] + ['winner']

df_list = []

for idx, row in df_first_two_home.iterrows():
    team_name_home = row['team_name_home']
    home_team_stats = row[home_stats]

    away_row = df_first_two_away.iloc[idx]
    team_name_away = away_row['team_name_away']
    away_team_stats = away_row[away_stats]
    
    home_team_list = home_team_stats.tolist()
    away_team_list = away_team_stats.tolist()

    first_stats = home_team_list + away_team_list
    second_stats = away_team_list + home_team_list

    first_team_won = row['wl_home']
    if first_team_won == 0:
        second_team_won = 1
    else:
        second_team_won = 0

    first_list = [team_name_home, team_name_away] + first_stats
    first_list.append(second_team_won)
    second_list = [team_name_away, team_name_home] + second_stats
    second_list.append(first_team_won)

    df_list.append(first_list)
    df_list.append(second_list)
    #print(first_list)
    #print(second_list)

df = pd.DataFrame(df_list, columns=new_stats_columns)
#print(df)

df.to_csv(r'C:\Users\jesus\.vscode\InspiritAI\basketball_datasets\model.csv', index=False)

#print(new_stats_columns)
    



#df_first_two = df_first_two_home.join(df_first_two_away)
#print(df_first_two)
#df_first_two.to_csv(r'C:\Users\jesus\.vscode\InspiritAI\basketball_datasets\p.csv', index=False)