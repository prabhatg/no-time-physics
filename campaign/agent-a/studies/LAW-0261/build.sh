#!/bin/bash
set -eu
g++ -O3 -std=c++17 -fPIC -shared kernel.cpp -o kernel.so
