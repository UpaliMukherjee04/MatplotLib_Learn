import matplotlib.pyplot as plt
import numpy as np

categories=np.array(["Grains","Fruits","Vegetables","Protein","Dairy","Sweets"])
values=np.array([4,3,2,5,3,1])

plt.bar(categories,values,color="red",
        width=0.3) #plot bar char as plt.bar(x,y)

plt.title("Food Pyramid",
          color="grey",
          fontfamily="Times New Roman",
          fontweight="bold",
          fontsize=20
)

plt.xlabel("Foods",
           color="grey",
           family="Times New Roman",
           fontweight="bold",
           fontsize=15)

plt.ylabel("Consumption",
           color="grey",
           family="Times New Roman",
           fontweight="bold",
           fontsize=15)

plt.tick_params(axis="both",colors="#ee4747")


plt.show()


