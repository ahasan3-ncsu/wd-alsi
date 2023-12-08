#!/usr/bin/env python

import sys
from statistics import mean

e_Al = -3.2998
e_Si = -4.60355625
e_Mg = -1.4841558837890625

def extract(fileName):
    with open(fileName, 'r') as f:
        jar = f.readlines()
    jar = jar[12:]

    E = []
    for line in jar:
        E.append(float(line.split()[2]))
    E = mean(E)

    tmp = jar[0].split()
    N_Al = float(tmp[-3])
    N_Si = float(tmp[-2])
    N_Mg = float(tmp[-1])
    Lx = float(tmp[5])
    Lz = float(tmp[7])

    gbe = (E - N_Al*e_Al - N_Si*e_Si - N_Mg*e_Mg) /2/Lx/Lz * 16
    return gbe

def main():
    GBEs = []

    files = sys.argv[1:]
    for file in files:
        ii = extract(file)
        GBEs.append(ii)

    print(GBEs)
    with open('gbe_tilt.txt', 'a') as f:
        name = files[0]
        f.write(f"{name[:name.find('/')]} = " + str(GBEs) + '\n')

if __name__ == '__main__':
    main()
