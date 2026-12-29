cd /tmp/m/r2; for p in $1; do for c in red blue green stripes picnic gold; do timeout 40 python3 playtable.py $p cup-$c 40 >/tmp/pc-$p-$c.log 2>&1 || echo FAIL $p $c; done; done
