#! /usr/bin/env python3

from flyin_pyrust._core import (
    hello_from_bin,
    solve_map_in_rust,
    launch_visualizer,
)
from flyin_pyrust.MapParser import MapParser


def main():
    print(f"{hello_from_bin()}")
    filename = "testmap.txt"
    map = MapParser(filename).parse()
    # print(f"{m}")
    result = solve_map_in_rust(map)
    print(result[0].drone_locations)
    launch_visualizer(result, map)


if __name__ == "__main__":
    main()
