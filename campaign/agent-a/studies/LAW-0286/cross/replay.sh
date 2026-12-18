#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python angular.py | diff -u angular.log -
python pairs.py | diff -u pairs.log -
python four.py | diff -u four.log -
python geometry.py | diff -u geometry.log -
echo 'Complementary chord contraction and two shared centers passed'
