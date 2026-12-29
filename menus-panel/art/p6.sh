# p6.sh jobfile
cd /tmp/m/r2; OMP_NUM_THREADS=1 xargs -P 4 -L1 sh -c '/tmp/m/v/bin/python pool6.py $0 $@ > /tmp/p6-$0-$3.log 2>&1 || tail -4 /tmp/p6-$0-$3.log' < $1
