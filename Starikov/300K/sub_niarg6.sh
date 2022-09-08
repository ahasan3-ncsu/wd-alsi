#!/bin/bash
#SBATCH -J "niarg6"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.niarg6 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.niarg6

printf "\nJob finished!\n"
date
