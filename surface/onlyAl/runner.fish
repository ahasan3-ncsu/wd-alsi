#!/usr/bin/fish

set tilts 120 130 150 190 340 350

for t in $tilts
    mkdir tilt_{$t}
    cd tilt_{$t}

    cp ../in.surface ../in.zones ../rdfmgRun.sh .
    ../repl_alsimg.py -a {$t} -S 0 -M 0 -i surface -o onlyAl_ -n 5
    ../submitter.py rdfmg in.onlyAl_*

    cd ..
end
