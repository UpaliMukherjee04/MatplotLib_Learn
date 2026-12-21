import matplotlib.pyplot as plt
import numpy as np

categories=np.array(["Grains","Fruits","Vegetables","Protein","Dairy","Sweets"])
values=np.array([4,3,2,5,3,1])

#colors of each division in order of categories
colors=["red","pink","purple","yellow","green","cyan"]

plt.pie(values,labels=categories,
        autopct="%1.2f",
        colors=colors,
        explode=[0,0,0,0,0.2,0],
        shadow=True,
        startangle=120)

plt.title("Food Pyramid Consumptions")

plt.show()