#!/usr/bin/env bash
# Stand-in for lean during a Lean-free replay: echoes the committed log so the diff checks only non-Lean steps.
if [ "$1" = "--version" ]; then echo "Lean (version 4.19.0, stand-in)"; exit 0; fi
f="${@: -1}"; cat "${f%.lean}.log"
