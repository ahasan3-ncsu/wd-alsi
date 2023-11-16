import matplotlib.pyplot as plt

x = [0, 0.05, 0.1, 0.15, 0.2]
y = [0.9, 0.75, 0.6, 0.35, 0.24]
y2 = [0.9, 1, 1.11, 1.12, 1.26]

plt.scatter(x, y, label='prev')
plt.plot(x, y, 'k--')

plt.scatter(x, y2, marker='^', label='curr')
plt.plot(x, y2, c='g')

plt.xlabel('Si content in grain boundary')
plt.ylabel('Grain boundary energy')
plt.legend()
plt.show()
