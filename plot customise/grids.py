import matplotlib.pyplot as plt
import numpy as np

x=[1,2,3,4,5]
y=[5,10,15,20,25]

plt.grid(axis="both",
         linewidth=2,
         color="grey",
         linestyle="solid")  #set to x/y/both

plt.plot(x,y)
plt.show()