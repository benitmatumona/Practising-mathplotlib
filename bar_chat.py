import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


labels = ["A", "B", "C"]
values = [1, 4, 10]


bars = plt.bar(labels, values)
patterns = ["/", "o", "*"]


for i in range(len(bars)):
    bars[i].set_hatch(patterns[i])


plt.show()
