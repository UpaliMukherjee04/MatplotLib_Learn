import matplotlib.pyplot as plt
import numpy as np

#class A
x1= [0,1,2,3,4,5,6,7,8,9]
y1=[55,60,63,65,70,72,76,80,86,92]

#class B
x2=[2,4,6,8,10,12,11,7,8,14]
y2=[78,81,84,92,94,97,91,88,85,80]

plt.scatter(x1,y1,color="purple",
            alpha=0.6,
            s=35,
            label="Class A") #study hours vs grades

plt.scatter(x2,y2,color="blue",
            alpha=0.5,
            s=45,
            label="Class B")

plt.title("Test Scores")
plt.xlabel("Hours studied")
plt.ylabel("Grade")

plt.legend() #to show labels for each graph 
plt.show()