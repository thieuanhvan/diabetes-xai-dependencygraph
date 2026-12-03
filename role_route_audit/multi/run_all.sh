#!/bin/bash
# runs all dataset x config x seed combinations, 4 at a time
cd "$(dirname "$0")"
jobs=()
for ds in ckd heart; do for cfg in declared indicators_locked; do for s in 42 123 2024 7 31337; do
  [ -f "out/${ds}_${cfg}_${s}_meta.json" ] && continue
  jobs+=("$ds $cfg $s"); done; done; done
printf '%s\n' "${jobs[@]}" | xargs -P 4 -L 1 sh -c 'python run_multi.py $0 $1 $2 2>&1 | grep -v "it/s" >> out/run_all.log'
echo DONE >> out/run_all.log
