#!/usr/bin/env bash
# Stand-in for lean during a Lean-free replay: echoes the committed log so the diff checks only non-Lean steps.
f="${@: -1}"; cat "${f%.lean}.log"
