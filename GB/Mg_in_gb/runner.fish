#!/usr/bin/fish

set tilts 120 130 150 190 340 350
set Nimp (seq 10 10 60)

for t in $tilts
    mkdir tilt_{$t}
    cd tilt_{$t}

    for im in $Nimp
        mkdir {$im}Mg_gb
        cd {$im}Mg_gb

        cp ../../in.grain ../../in.zones ../../rdfmgRun.sh .
        ../../repl_alsimg.py -a {$t} -S 0 -M {$im} -i grain -o {$im}Mg_gb_ -n 5
        ../../submitter.py rdfmg in.{$im}Mg_gb_*

        cd ..
    end

    cd ..
end
