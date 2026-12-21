import matplotlib.pyplot as plt
import numpy as np

scores = np.random.normal(loc=80,scale =10,size=100) #scale gives the standard deviation
scores=np.clip(scores,0,100) #set bounds

plt.hist(scores,bins=10,
        color="#ccccff",
        edgecolor="purple")

plt.title("Exam Scores")
plt.xlabel("Scores")
plt.ylabel("Number of Students")

plt.show()