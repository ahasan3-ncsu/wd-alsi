#!/usr/bin/env python

import itertools
import matplotlib.pyplot as plt
from statistics import mean, stdev

SiNum = list(range(0, 61, 10))
SiNum = [4*x for x in SiNum]
#exec(open('Si_in_gb.py').read())
#exec(open('Si_in_bulk.py').read())
exec(open('Mg_in_gb.py').read())
exec(open('Mg_in_bulk.py').read())

markers = itertools.cycle(('o','s','p','v','x','+'))
tints = itertools.cycle((0.2,0.8,0.4,0.6,0.0,1.0))
lines = itertools.cycle(('-', '--', ':', '-.', (0, (5, 10)), (0, (3, 1, 1, 10))))
labels = itertools.cycle(('120', '130', '150', '190', '340', '350'))

plt.figure(figsize=(5,4))

for gbEnergs, bulkEnergs in zip(BigARR2, BigARR3):
    Gmeans = []; Bmeans =[]
    for ge, be in zip(gbEnergs, bulkEnergs):
        Gmeans.append(mean(ge))
        Bmeans.append(mean(be))

    means = []
    for x, y in zip(Gmeans, Bmeans):
        means.append(x - y)

    plt.plot(SiNum, means, color=plt.cm.jet(next(tints)),
             marker=next(markers), label=next(labels))

#plt.ylim(-0.50, 0.10)
plt.ylim(-0.30, 0.05)
#plt.xlabel('Number of Si atoms in the grain boundary')
plt.xlabel('Number of Mg atoms in the grain boundary')
#plt.ylabel(r'Grain boundary segregation energy of Si (Jm$^{-2}$)')
plt.ylabel(r'Grain boundary segregation energy of Mg (Jm$^{-2}$)')
plt.legend(ncol=2)
plt.tight_layout()
#plt.savefig('Si_seg.jpg', dpi=300)
plt.savefig('Mg_seg.jpg', dpi=300)
