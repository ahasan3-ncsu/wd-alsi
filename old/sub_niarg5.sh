#!/bin/bash
#SBATCH -J "niarg5"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.niarg5 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.niarg5

printf "\nJob finished!\n"
date
