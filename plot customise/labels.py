import matplotlib.pyplot as plt
import numpy as np

x=np.array([2023,2024,2025,2026]) 
y1=np.array([15,26,34,22])
y2=np.array([17,23,38,5])  
y3=np.array([23,55,12,10])

plt.title("Class size",fontsize=25,
          family="Arial",
          fontweight="bold",
          color="#cc0000")

plt.xlabel("Year",fontsize="18",
           family="Arial",
           fontweight="bold",
           color="#cc0000")

plt.ylabel("Students",fontsize="18",
           family="Arial",
           fontweight="bold",
           color="#cc0000")

plt.plot(x,y1)
plt.plot(x,y2)
plt.plot(x,y3)

#plt.xticks(x) #display exact values of x as in the array

plt.tick_params(axis="both",
                colors="#ff6666")


plt.show()