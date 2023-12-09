#!/usr/bin/env python

import itertools
import matplotlib.pyplot as plt
from statistics import mean, stdev

SiFrac = [0, 0.25, 0.5, 0.75, 1]
exec(open('bothSiMg_on_surf.py').read())
exec(open('bothSiMg_in_gb.py').read())

markers = itertools.cycle(('o','s','p','v','x','+'))
tints = itertools.cycle((0.2,0.8,0.4,0.6,0.0,1.0))
lines = itertools.cycle(('-', '--', ':', '-.', (0, (5, 10)), (0, (3, 1, 1, 10))))
labels = itertools.cycle((r'$N_{imp}=80$', r'$N_{imp}=160$', r'$N_{imp}=240$'))

plt.figure(figsize=(5,4))

for surfEnergs, gbEnergs in zip(BigARR1, BigARR2):
    Smeans = []; Gmeans = []
    for se, ge in zip(surfEnergs, gbEnergs):
        Smeans.append(mean(se))
        Gmeans.append(mean(ge))

    means = []
    for x, y in zip(Smeans, Gmeans):
        means.append(2*x - y)

    plt.plot(SiFrac, means, color=plt.cm.jet(next(tints)),
             marker=next(markers), label=next(labels))

plt.ylim(1.00, 1.50)
plt.xlabel(r'$N_{Si}/N_{imp}$')
plt.ylabel(r'Grain boundary cohesive energy (Jm$^{-2}$)')
plt.legend()
plt.tight_layout()
plt.savefig('bothSiMg_coh.jpg', dpi=300)
