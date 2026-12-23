from .Map import Map


class PyState:
    @property
    def drone_locations(self) -> list[int]: ...

    @property
    def are_drones_restricted(self) -> list[bool]: ...


def hello_from_bin() -> str: ...


def solve_map_in_rust(map: Map) -> list[PyState]: ...


def launch_visualizer(states: list[PyState], map: Map) -> None: ...
