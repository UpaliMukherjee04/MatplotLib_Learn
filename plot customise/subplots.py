import matplotlib.pyplot as plt
import numpy as np

#figure= the entire canvas
#Ax = A single slot(subject)

x=np.array([1,2,3,4,5])


fig,axes=(plt.subplots(2,2))  #plt.subplots(rows,colums)

#subplot 1
axes[0,0].plot(x,x**2,color="red")
axes[0,0].set_title("x^2")

#subplot 2
axes[0,1].plot(x,x*2,color="green")
axes[0,1].set_title("x*2")

#subplot 3
axes[1,0].plot(x,x**3,color="purple")
axes[1,0].set_title("x^3")

#subplot 4
axes[1,1].plot(x,x*4,color="orange")
axes[1,1].set_title("x*4")

plt.tight_layout()

plt.show()

