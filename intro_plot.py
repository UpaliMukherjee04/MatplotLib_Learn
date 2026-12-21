import matplotlib.pyplot as plt
import numpy as np

#np is faster than python lists

x=np.array([2023,2024,2025,2026]) #years-x coordinates
y=np.array([15,26,34,22])  #number of students in  class-y coordinate

#plt.plot(y)-start from 0 
#plt.plot(x) 
 
plt.plot(x,y)
plt.show()   #line graph

