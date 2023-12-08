#!/usr/bin/fish

set Nimp 20 40 60
set frac 0.25 0.50 0.75

for im in $Nimp
	mkdir SiMg_{$im}
	cd SiMg_{$im}

	for fr in $frac
		mkdir {$fr}Si_surf
		cd {$fr}Si_surf
		
		set Nsi (math {$im} x {$fr})
		set Nmg (math {$im} - {$Nsi})
		cp ../../in.surface ../../in.zones ../../rdfmgRun.sh .
		../../repl_alsimg.py -a 130 -S {$Nsi} -M {$Nmg} -i surface -o {$fr}Si_surf_ -n 5
		../../submitter.py rdfmg in.{$fr}Si_surf_*
	
		cd ..
	end

	cd ..
end
