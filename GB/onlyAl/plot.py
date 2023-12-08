import numpy as np
import matplotlib.pyplot as plt
from statistics import mean, stdev
#plt.rcParams['text.usetex'] = True

GBEs = [[0.6197205375960229, 0.622554651473302, 0.6230227112209811,
            0.6238934181020439, 0.6177559128227156],
        [0.7167509953066465, 0.7227167918071226, 0.7174862101628976,
            0.7252320797825971, 0.7199021538730711],
        [0.6497215888555444, 0.6519853739078875, 0.6530584479244952,
            0.6489267697371046, 0.6532595529136125],
        [0.5285009546752272, 0.5279467268418488, 0.5286916719434064,
            0.52932415478913, 0.5309278442368198],
        [0.4770728170140298, 0.47969915785738776, 0.47683962076306025,
            0.477244495726589, 0.4768476250259969],
        [0.596991691302909, 0.5971314736532313, 0.5970633288686641,
            0.5987878096770671, 0.5966887621256958]]

means = []; devs = []
for gbes in GBEs:
    means.append(mean(gbes))
    devs.append(stdev(gbes))

mang = []
tilts = [120, 130, 150, 190, 340, 350]
for t in tilts:
    p = t // 100
    q = (t % 100) // 10
    mang.append(360 * np.arctan(p/q) / np.pi)

means = [x for _, x in sorted(zip(mang, means))]
devs = [x for _, x in sorted(zip(mang, devs))]
mang = sorted(mang)

plt.figure(figsize=(5,4))
plt.errorbar(mang, means, devs, color=plt.cm.jet(0.2), fmt='o',
        elinewidth=1, capsize=5, capthick=1, label='This Work')

csl = [r'$\Sigma$41(190)', r'$\Sigma$13(150)', r'$\Sigma$5(130)',
        r'$\Sigma$5(120)', r'$\Sigma$17(350)', r'$\Sigma$25(340)']
for i, txt in enumerate(csl):
    plt.annotate(txt, (mang[i]-2, 0.8), rotation=45)

mang2 = [0, *mang, 90]
gbe2 = [0, *means, 0]
plt.plot(mang2, gbe2)

plt.xlim(0, 90)
plt.ylim(0, 0.8)
plt.xlabel('Misorientation angle (deg)')
plt.ylabel(r'Grain boundary energy (Jm$^{-2}$)')
plt.legend()
plt.tight_layout()
plt.show()
