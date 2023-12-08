#!/usr/bin/env python

import sys

files = sys.argv[1:]
print(files)

for file in files:
    with open(file, 'r') as f:
        jar = f.readlines()

    vals = jar[-1].split()
    e = float(vals[2]) / float(vals[-1])
    print(e)
