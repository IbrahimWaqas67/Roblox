import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
Roblox=pd.read_csv("roblox_games_data.csv")
Xeno=Roblox[Roblox["AgeRecommendation"]=="All Ages"]
print (Xeno["Title"].unique())
print (Xeno["Title"].nunique())
Hallow=Roblox[Roblox["VoiceChat"]=="Supported"]
print (Hallow["Title"])
Ember=Roblox[(Roblox["Active"]>10000)&(Roblox["VoiceChat"]=="Supported")]
print (Ember)
Seedling=Roblox["Active"].max()
print (Seedling)
Qwerty=Roblox["Favorites"].min()
print (Qwerty)
GitHub=Roblox.groupby("AgeRecommendation")["ServerSize"].mean()
print (GitHub)
dB=Roblox.groupby("Genre")["Visits"].sum()
print (dB)
Robux=Roblox.sort_values(by="Likes",ascending=False).head(5)
print (Robux)
plt.figure()
plt.bar(GitHub.index,GitHub.values)
plt.xlabel("AgeRecommendation")
plt.ylabel("ServerSize")
plt.title("Information")
plt.show()
dB=dB.head(5)
plt.figure ()
plt.plot (dB.index,dB.values)
plt.xlabel ("Genre")
plt.ylabel ("Visits")
plt.title ("Information")
plt.show ()