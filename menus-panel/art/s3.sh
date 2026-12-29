# s3.sh PX SAMPLES
cd /tmp/m/r2; seq 0 9 | OMP_NUM_THREADS=1 xargs -P4 -I{} sh -c "/tmp/m/v/bin/python season3d.py /tmp/m/r2/out/s3/{}.png $1 $2 {} 10 > out/s3/{}.log 2>&1; grep -i 'error' out/s3/{}.log"
