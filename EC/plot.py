import matplotlib.pyplot as plt

temp = list(range(0, 401, 100))

c11 = [110.53, 107.59, 107.02, 107.16, 105.88]
c12 = [60.90, 57.57, 57.38, 56.56, 57.85]
c44 = [28.39, 28.34, 27.93, 28.02, 26.03]

c11_dft = [107.75, 107.75, 106.27, 104.43, 102.21]
c12_dft = [56.09, 56.46, 56.09, 55.72, 55.35]
c44_dft = [31.00, 30.63, 29.89, 28.41, 27.31]


plt.figure(figsize=(5,4))

plt.plot(temp, c11, marker='o', color=plt.cm.jet(0.1), label='C11 MD')
plt.plot(temp, c11_dft, marker='s', ls=':', color=plt.cm.jet(0.3), label='C11 DFT')

plt.plot(temp, c12, marker='x', color=plt.cm.jet(0.4), label='C12 MD')
plt.plot(temp, c12_dft, marker='P', ls=':', color=plt.cm.jet(0.6), label='C12 DFT')

plt.plot(temp, c44, marker='v', color=plt.cm.jet(0.7), label='C44 MD')
plt.plot(temp, c44_dft, marker='1', ls=':', color=plt.cm.jet(0.9), label='C44 DFT')

plt.xlabel('Temperature (K)')
plt.ylabel('Elastic constants (GPa)')
plt.ylim([0, 120])
plt.legend(ncol=3)
plt.tight_layout()
plt.savefig('elastic_const_Al.jpg', dpi=300)
