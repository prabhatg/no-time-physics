cd /home/claude/scratch/r323b
export PYTHONPATH=$PWD PYTHONDONTWRITEBYTECODE=1
/home/claude/scratch/z3v/bin/python /home/claude/scratch/c323/c7_lift.py $1 $2 > /home/claude/scratch/c323/c7/pt_${1}_${2}.out 2>&1
