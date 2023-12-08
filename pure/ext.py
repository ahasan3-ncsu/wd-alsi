#!/usr/bin/env python

import sys
from statistics import mean

files = sys.argv[1:]
print(files)

for file in files:
    with open(file, 'r') as f:
        jar = f.readlines()
    jar = jar[12:]

    E = []
    for line in jar:
        E.append(float(line.split()[2]))

    e = mean(E) / float(jar[0].split()[-1])
    print(e)
