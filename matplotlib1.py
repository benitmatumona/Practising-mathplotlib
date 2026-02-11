import matplotlib.pyplot as plt

months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
temperatures = [10, 12, 15, 18, 22, 25, 28, 30, 25, 20, 15, 10]

plt.plot(months, temperatures)
plt.xlabel('months')
plt.ylabel('temperatures')
plt.show()