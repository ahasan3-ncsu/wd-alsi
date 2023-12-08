rsync -avz \
    --exclude 'dump.*' \
    --exclude 'slurm*' \
    --exclude 'sub_*.sh' \
    --exclude 'in.surface' \
    --exclude 'in.zones' \
    --exclude 'log.lammps' \
    --exclude 'rdfmgRun.sh' \
    ahasan3@rdfmg.ne.ncsu.edu:~/research/AlSiMg/surface/bothSiMg \
    ./
