cd /tmp/h/art; px=$1; sm=$2; shift 2
for n in $@; do echo $n; done | xargs -P 3 -I{} sh -c "/tmp/h/v/bin/python house.py {} $px $sm > log.{} 2>&1; grep -E '^[A-Za-z]*Error|rror:' log.{} | tail -2"
