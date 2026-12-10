#!/bin/sh
# Run from a new workspace already restored with B225-T594-peer/restore.sh.
set -eu
bd --no-daemon create 'LAW-0032 public balanced-split rule' --id pub-law-0032-split-freeze -d 'Issue 75, calibration-only freeze 5742b39bdff24351b7f4e529e4fd04e2a87c5c5b' --silent
bd --no-daemon close pub-law-0032-split-freeze --reason 'Public frozen candidate'
bd --no-daemon create 'LAW-0032 terminal-count equivalence and four-arrival discriminator' --id pub-law-0032-order-witness -d 'Issue 75, preregistration 7574138216. Exact simulation supplement; zero count.' --silent
bd --no-daemon dep add pub-law-0032-order-witness pub-law-0032-split-freeze
bd --no-daemon close pub-law-0032-order-witness --reason 'All 91 fixed-prefix bins and both order laws verified'
bd --no-daemon dep cycles
