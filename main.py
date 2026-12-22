#! /usr/bin/env python3

from flyin_pyrust._core import hello_from_bin, solve_map_in_rust
from flyin_pyrust.MapParser import MapParser


def main():
    print(f"{hello_from_bin()}")
    filename = "testmap.txt"
    m = MapParser(filename).parse()
    # print(f"{m}")
    solve_map_in_rust(m)


if __name__ == "__main__":
    main()
