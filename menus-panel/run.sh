#!/bin/bash
# Asks six made-up players about the menus, then has them argue. Rounds 1 and 2 ran half on Codex and half on Antigravity; rounds 3 and 4 ran all on Antigravity, everyone at once, because Codex was busy.
# Rounds 1 and 2 used old/. Usage now: ./run.sh 3   then   ./run.sh 4
cd "$(dirname "$0")"; mkdir -p out; R=$1
ask(){ local id=$1 tool=$2 P; P=$(python3 -c "import json,sys;print(open('round$R.txt').read().replace('{WHO}',json.load(open('people.json'))['$id']))")
 if [ -s "out/r$R-$id.txt" ]; then return; fi
 if [ $tool = codex ]; then codex exec --skip-git-repo-check --sandbox read-only -o "out/r$R-$id.txt" $(for f in screens/*.jpg; do printf -- '-i %s ' $f; done) -- "$P" >"out/log-r$R-$id" 2>&1 </dev/null
 else agy -p "$P" --model gemini-helium-high --output-format json --print-timeout 9m >"out/log-r$R-$id" 2>&1 </dev/null; python3 - "out/log-r$R-$id" "out/r$R-$id.txt" <<'P'
import json,sys
t=open(sys.argv[1]).read();i=t.find('{')
try:
    d=json.loads(t[i:]);s=next((d[k] for k in('response','result','text','output','message') if isinstance(d.get(k),str)),json.dumps(d,indent=1))
except Exception: s=t
open(sys.argv[2],'w').write(s)
P
 fi; echo "$id: $(wc -w <"out/r$R-$id.txt") words"; }
for i in college artist skeptic highschool ranked casual; do ask $i agy & done
wait
