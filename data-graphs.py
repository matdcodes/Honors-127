import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv('RTrainData.csv')

#Walkability vs Niche
plt.scatter(x=df["Walkability"], y=df["Niche"])
plt.xlabel("Walkability")
plt.ylabel("Niche")
plt.gca().invert_yaxis()

plt.savefig("figure1.png")
#Niche vs Median Income
plt.scatter(x=df["Niche"], y=df["Median Income"])
plt.xlabel("Niche")
plt.ylabel("Median Income")
plt.gca().invert_xaxis()

plt.savefig("figure2.png")
#Niche vs Median Rent
plt.scatter(x=df["Niche"], y=df["Median Rent"])
plt.xlabel("Niche")
plt.ylabel("Median Rent")
plt.gca().invert_xaxis()

plt.savefig("figure3.png")
