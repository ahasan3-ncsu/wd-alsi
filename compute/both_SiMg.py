#!/usr/bin/env python

import itertools
import matplotlib.pyplot as plt
from statistics import mean, stdev

SiFrac = [0, 0.25, 0.5, 0.75, 1]
exec(open('bothSiMg_on_surf.py').read())
#exec(open('bothSiMg_in_gb.py').read())

markers = itertools.cycle(('o','s','p','v','x','+'))
tints = itertools.cycle((0.2,0.8,0.4,0.6,0.0,1.0))
lines = itertools.cycle(('-', '--', ':', '-.', (0, (5, 10)), (0, (3, 1, 1, 10))))
labels = itertools.cycle((r'$N_{imp}=40$', r'$N_{imp}=80$', r'$N_{imp}=120$'))
#labels = itertools.cycle((r'$N_{imp}=80$', r'$N_{imp}=160$', r'$N_{imp}=240$'))

plt.figure(figsize=(5,4))

for surfEnergs in BigARR:
    means = []; devs = []
    for energs in surfEnergs:
        means.append(mean(energs))
        devs.append(stdev(energs))

    plt.plot(SiFrac, means, color=plt.cm.jet(next(tints)),
             marker=next(markers), label=next(labels))

plt.ylim(0.65, 0.90)
#plt.ylim(0.10, 0.50)
plt.xlabel(r'$N_{Si}/N_{imp}$')
plt.ylabel(r'Surface energy (Jm$^{-2}$)')
#plt.ylabel(r'Grain boundary energy (Jm$^{-2}$)')
plt.legend()
plt.tight_layout()
plt.savefig('bothSiMg_surf.jpg', dpi=300)
#plt.savefig('bothSiMg_gb.jpg', dpi=300)
