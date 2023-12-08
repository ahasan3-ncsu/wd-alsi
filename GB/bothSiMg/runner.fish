#!/usr/bin/fish

set Nimp 20 40 60
set frac 0.25 0.50 0.75

for im in $Nimp
	mkdir SiMg_{$im}
	cd SiMg_{$im}

	for fr in $frac
		mkdir {$fr}Si_gb
		cd {$fr}Si_gb
		
		set Nsi (math {$im} x {$fr})
		set Nmg (math {$im} - {$Nsi})
		cp ../../in.grain ../../in.zones ../../rdfmgRun.sh .
		../../repl_alsimg.py -a 130 -S {$Nsi} -M {$Nmg} -i grain -o {$fr}Si_gb_ -n 5
		../../submitter.py rdfmg in.{$fr}Si_gb_*
	
		cd ..
	end

	cd ..
end
