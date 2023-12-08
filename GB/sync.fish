rsync -avz \
    --exclude 'dump.*' \
    --exclude 'slurm*' \
    --exclude 'sub_*.sh' \
    --exclude 'in.grain' \
    --exclude 'in.zones' \
    --exclude 'log.lammps' \
    --exclude 'rdfmgRun.sh' \
    ahasan3@rdfmg.ne.ncsu.edu:~/research/AlSiMg/GB/bothSiMg \
    ./
