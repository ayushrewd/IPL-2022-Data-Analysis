#                                                             IMPORTING THE LIBRARIES 
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import cufflinks as cf
#                                                               LOADING THE DATASET

df = pd.read_csv("IPL.csv")
#print(df.shape)                #TO SEE ROW AND COLUMNS 

#NOW SEE HOW MANY NULL VALUES INTOTAL
#print (df.isnull().sum())

# q1 which team won the most matches ?
#match_wins = df['match_winner'].value_counts()
#sns.barplot(y = match_wins.index , x = match_wins.values , palette = 'viridis' )
#plt.title("MOST WINS BY TEAM IN IPL 2022") 
#plt.show()
# q2 which option team opt when they won the tosses  ?
#sns.countplot(x = df['toss_decision'] , palette="viridis" )
#plt.title("TOSS DECISION CHOOSED BY CAPTAIN IN IPL 2022")
#plt.show()

#q3 toss winner vs match winner 
#count = df[df['toss_winner'] == df['match_winner']] ['match_id'].count() #means 36 teams won toss and match in same match 
#percentage = (count*100)/df.shape[0]
#print(percentage)

#q4 How do team wins ? (Runs vs Wickets)
#sns.countplot(x = df['won_by'] , palette= "rainbow")
#plt.title("team winning percentage in runs vs wickets")
#plt.show()

# KEY PLAYER PERFORMANCES 

#Q1- MOST "POTM" AWARDS 
#count = df['player_of_the_match'].value_counts().head(10)
#print(count)
#sns.barplot( x = count.values , y = count.index , palette = "mako")
#plt.title("MOST POTM")
#plt.show()

#q2 - top 2 scorers
#high = df.groupby("top_scorer")['highscore'].sum().sort_values(ascending = False).head(2)
#high.plot(kind = 'barh')
#plt.show()

#q3 best bowling figures
#df['highest_wickets'] = df['best_bowling_figure'].apply(lambda x:x.split("--")[0])
#df['highest_wickets'] = df['highest_wickets'].astype(int)
#top_bowlers = df.groupby('best_bowling')['highest_wickets'].sum().sort_values(ascending = False).head(10)
#top_bowlers.plot(kind = "barh")
#plt.show()

        # venue Analysis #
#q1 most matches played by venue
#venue_count = df['venue'].value_counts()
#print(venue_count)   
#sns.barplot ( y = venue_count.index , x = venue_count.values )
#plt.show()

# CUSTOM QUESTIONS & INSIGHTS
# Q1 WHO WON THE HIGHEST MARGIN BY RUNS ?
#print(df[df("won_by") == "Runs"].sort_values(by = 'margin',ascending = False).head(1)[['match_winner' , 'margin']])

#q3- which plyer had the highest individual score ?
#df[df["highscore"]== df['highscore'].max()][["top_scorer",'highscore']]

#q4- best bowling fig. == highest wicket in match

#df[df['highest_wickets'] == df['highest_wickets'].max()][['best_bowling_figure]]