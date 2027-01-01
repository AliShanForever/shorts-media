#!/bin/bash
# bash check.sh NAME   (in WORK) measures every hit. gap = space between the two bodies at the moment of contact, short = how far a fist misses.
sed 's/int main(int c,char\*\*v){/int check();int main(int c,char**v){if(c>1\&\&!strcmp(v[1],"check"))return check();/' kit.hpp > kit_c.hpp
sed 's/"kit.hpp"/"kit_c.hpp"/' "$1.cpp" > "c_$1.cpp"; "$(command -v clang++ || command -v g++)" -std=c++20 -O2 -march=native -fno-math-errno -w -DCHECK -I. "c_$1.cpp" -o chk 2>&1 | grep error | head
./chk check > "$1.hits.txt"; grep -v -E '^pen|^$' "$1.hits.txt"; echo "--- passing through (none is best, small brushes are fine)"; grep '^pen' "$1.hits.txt" | head -40
