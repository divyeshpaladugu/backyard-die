# j5.sh jobfile : each line is the arguments for season5.py
cd /tmp/m/r2; OMP_NUM_THREADS=1 xargs -P 4 -L1 sh -c '/tmp/m/v/bin/python season5.py $0 $@ > /tmp/s5-$0-$3.log 2>&1 || tail -4 /tmp/s5-$0-$3.log' < $1
