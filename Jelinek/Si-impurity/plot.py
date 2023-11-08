import matplotlib.pyplot as plt

x = [0, 0.05, 0.1, 0.15, 0.2]
y = [0.9, 0.75, 0.6, 0.35, 0.24]

plt.scatter(x, y)
plt.plot(x, y, c='k')

plt.xlabel('Si content in grain boundary')
plt.ylabel('Grain boundary energy')
plt.show()
