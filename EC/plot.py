import matplotlib.pyplot as plt

temp = list(range(0, 401, 100))
c11 = [112.08, 114.28, 115.32, 115.91, 116.23]
c12 = [61.88, 62.73, 63.40, 64.07, 64.75]
c44 = [28.85, 29.72, 29.80, 29.57, 29.20]

plt.figure(figsize=(5,4))
plt.plot(temp, c11, marker='o', color=plt.cm.jet(0.2), label='C11')
plt.plot(temp, c12, marker='x', color=plt.cm.jet(0.5), label='C12')
plt.plot(temp, c44, marker='v', color=plt.cm.jet(0.8), label='C44')

plt.xlabel('Temperature (K)')
plt.ylabel('Elastic constants (GPa)')
plt.ylim([0, 120])
plt.legend()
#plt.show()
plt.tight_layout()
plt.savefig('elastic_const_Al.jpg', dpi=300)
