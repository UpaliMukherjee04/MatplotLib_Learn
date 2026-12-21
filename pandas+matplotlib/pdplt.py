import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df = pd.read_csv("studyHabits.csv")

type_count=df["AI_Usage_Purpose"].value_counts(ascending=True)  #like count in sql

plt.barh(type_count.index,type_count.values,color="#ccccff",
        edgecolor="black",
        height=0.4) #horizontal bar chart

plt.title("AI Usage Reasons in Students",color="black",fontsize=20,
        family="Times New Roman")

plt.xlabel("AI Usage Purpose",
           family="Times New Roman",
           fontsize=15)
plt.ylabel("Number of Students",
           family="Times New Roman",
           fontsize=15)

plt.tight_layout()

plt.show()