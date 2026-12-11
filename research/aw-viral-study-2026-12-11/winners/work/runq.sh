until [ -s work/m2_E.out ]; do sleep 2; done
cp work/m2_E.json.part work/m2_E2.json.part; cp work/m2_E.json.part work/m2_all.part
python work/match2.py -2 -1 1.3 "E:/Shorts" work/m2_E2.json > work/m2_E2.out 2> work/m2_E2.err
cp work/m2_E2.json work/m2_all.part
python work/match2.py -2 8 1.3 "X:/Claude Projects" work/m2_X.json > work/m2_X.out 2> work/m2_X.err
echo done > work/runq.done
