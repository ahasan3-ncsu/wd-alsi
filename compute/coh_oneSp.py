#!/usr/bin/env python

import itertools
import matplotlib.pyplot as plt
from statistics import mean, stdev

SiNum = list(range(0, 61, 10))
#SiNum = [2*x for x in SiNum]
SiNum = [4*x for x in SiNum]
exec(open('Si_on_surf.py').read())
exec(open('Si_in_gb.py').read())
#exec(open('Mg_on_surf.py').read())
#exec(open('Mg_in_gb.py').read())

markers = itertools.cycle(('o','s','p','v','x','+'))
tints = itertools.cycle((0.2,0.8,0.4,0.6,0.0,1.0))
lines = itertools.cycle(('-', '--', ':', '-.', (0, (5, 10)), (0, (3, 1, 1, 10))))
labels = itertools.cycle(('120', '130', '150', '190', '340', '350'))

plt.figure(figsize=(5,4))

for surfEnergs, gbEnergs in zip(BigARR1, BigARR2):
    Smeans = []; Gmeans = []
    for se, ge in zip(surfEnergs, gbEnergs):
        Smeans.append(mean(se))
        Gmeans.append(mean(ge))

    means = []
    for x, y in zip(Smeans, Gmeans):
        means.append(2*x - y)

    plt.plot(SiNum, means, color=plt.cm.jet(next(tints)),
             marker=next(markers), label=next(labels))

plt.ylim(0.80, 1.40)
plt.xlabel('Number of Si atoms in the grain boundary')
#plt.xlabel('Number of Mg atoms in the grain boundary')
plt.ylabel(r'Grain boundary cohesive energy (Jm$^{-2}$)')
plt.legend(ncol=2)
plt.tight_layout()
plt.savefig('Si_coh.jpg', dpi=300)
#plt.savefig('Mg_coh.jpg', dpi=300)
