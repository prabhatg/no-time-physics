#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c protocol.sha256
sha256sum -c lock.sha256
exec python3 replay.py
