# r4.sh PX SAMPLES [names]
cd /tmp/m/r2;mkdir -p out/r4;P=$1;S=$2;shift 2;printf '%s\n' ${@:-yard living kitchen game movie top roof living-dark kitchen-dark game-dark movie-dark} | OMP_NUM_THREADS=1 xargs -P 4 -I{} sh -c "/tmp/m/v/bin/python rooms4.py {} $P $S > /tmp/r4-{}.log 2>&1; grep -A3 -i 'error' /tmp/r4-{}.log || true"
