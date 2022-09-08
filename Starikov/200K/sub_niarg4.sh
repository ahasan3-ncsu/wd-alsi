#!/bin/bash
#SBATCH -J "niarg4"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.niarg4 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.niarg4

printf "\nJob finished!\n"
date
