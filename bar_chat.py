import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


labels = ["A", "B", "C"]
values = [1, 4, 10]

bar = plt.bar(labels, values)
bar[0].set_hatch("/")
bar[1].set_hatch("\\")
bar[2].set_hatch("|")

plt.show()