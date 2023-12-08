#!/bin/bash
#SBATCH -J "niarg1"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.niarg1 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.niarg1

printf "\nJob finished!\n"
date
