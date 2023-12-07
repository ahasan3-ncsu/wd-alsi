#!/usr/bin/env python3

import math
import argparse
from random import randint

parser = argparse.ArgumentParser(description='Replicate lammps input files!')
parser.add_argument('-l', '--latt', default=4.05, metavar='', help='lattice constant', type=float)
parser.add_argument('-a', '--tilt', default=130, metavar='', help='lattice tilt angle', type=int)
parser.add_argument('-x', '--xdim', default=50, metavar='', help='x dimension length', type=int)
parser.add_argument('-y', '--ydim', default=150, metavar='', help='y dimension length', type=int)
parser.add_argument('-z', '--zdim', default=30, metavar='', help='z dimension length', type=int)
parser.add_argument('-S', '--silicon', default=5, metavar='', help='number of Si atoms', type=int)
parser.add_argument('-M', '--magnesium', default=5, metavar='', help='number of Mg atoms', type=int)
parser.add_argument('-t', '--temp', default='400', metavar='', help='temperature in kelvin')
parser.add_argument('-i', '--input', default='grain', metavar='', help='input file name')
parser.add_argument('-o', '--output', default='niarg', metavar='', help='output file name')
parser.add_argument('-n', '--number', default=1, metavar='', help='replication number', type=int)
args = parser.parse_args()

p = args.tilt // 100
q = (args.tilt % 100) // 10

k = args.latt * math.sqrt(p*p + q*q)
xh = k * (args.xdim//k + 1) / 2
yh = k * (args.ydim//k + 1) / 2
zh = args.latt * (args.zdim//args.latt + 1) / 2

with open(f'in.{args.input}', 'r') as f:
    jar = f.readlines()

jar = ''.join(jar)

jar = jar.replace('__LATT', f'{args.latt}', 1)
jar = jar.replace('__RUN', f'{p}', 1)
jar = jar.replace('__RISE', f'{q}', 1)
jar = jar.replace('__xHALF', f'{xh}', 1)
jar = jar.replace('__yHALF', f'{yh}', 1)
jar = jar.replace('__zHALF', f'{zh}', 1)
jar = jar.replace('__SINUM', f'{args.silicon}', 1)
jar = jar.replace('__MGNUM', f'{args.magnesium}', 1)
jar = jar.replace('__TEMP', f'{args.temp}', 1)

for x in range(args.number):
    foo = jar.replace('__GRAIN', f'{args.output}{x+1}')
    foo = foo.replace('__SEED', f'{randint(10000,99999)}', 1)
    with open(f'in.{args.output}{x+1}', 'w') as f:
        f.write(foo)
