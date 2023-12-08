#!/usr/bin/fish

set tilts 120 130 150 190 340 350
set Nimp (seq 20 20 120)

for t in $tilts
    mkdir tilt_{$t}
    cd tilt_{$t}

    for im in $Nimp
        mkdir {$im}Si_bulk
        cd {$im}Si_bulk

        cp ../../in.grain ../../in.zones ../../rdfmgRun.sh .
        ../../repl_alsimg.py -a {$t} -S {$im} -M 0 -i grain -o {$im}Si_bulk_ -n 5
        ../../submitter.py rdfmg in.{$im}Si_bulk_*

        cd ..
    end

    cd ..
end
