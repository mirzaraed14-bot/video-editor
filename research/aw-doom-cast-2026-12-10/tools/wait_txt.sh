#!/bin/bash
for i in $(seq 1 112); do [ -f "$1" ] && { cat "$1"; exit 0; }; grep -qE "FAIL|BLOCKED|REFUSED" src/queueS.log src/queueT.log 2>/dev/null && break; sleep 5; done
echo "not yet"; tail -2 src/queueS.log src/queueT.log
