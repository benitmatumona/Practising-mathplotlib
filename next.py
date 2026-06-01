import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


x = [0, 1, 2, 3, 4, 5]
y = [0, 2, 4, 6, 8, 10]

x2 = np.arange(0, 4, 0.5)


plt.plot(x[:3], y[:3], "b.--", label="2x")
plt.plot(x[2:], y[2:], "b", label="2x")

plt.plot(x2[:5], x2[:5] ** 2, "r", label="x^2")
plt.plot(x2[4:], x2[4:] ** 2, "r--")

plt.show()