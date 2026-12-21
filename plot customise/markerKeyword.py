import matplotlib.pyplot as plt
import numpy as np

x=np.array([2023,2024,2025,2026]) 
y1=np.array([15,26,34,22])
y2=np.array([17,23,38,5])  
y3=np.array([23,55,12,10])

lineStyle=dict(marker=".",markersize=15,
         markerfacecolor="red",
         markeredgecolor='red', #mec for markeredgecolor
         linestyle="dashed", #None for no line or solid/dotted
         linewidth=2,#1 by default
         )

plt.plot(x,y1,marker=".",markersize=15,
         markerfacecolor="red",
         markeredgecolor='red', 
         linestyle="dashed", 
         linewidth=2)

plt.plot(x,y2,marker=".",markersize=15,
         markerfacecolor="red",
         markeredgecolor='red', 
         linestyle="solid", 
         linewidth=2,)

plt.plot(x,y3,color="green",**lineStyle) #directly unpack dictionary


plt.show()