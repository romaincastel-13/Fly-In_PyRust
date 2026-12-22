#! /usr/bin/env python3
"""Store map topology and compute candidate shortest routes.

This module defines the ``Map`` class, which keeps hubs and connections and
precomputes shortest path candidates for the planner.
"""

from .Hub import Hub


class Map:
    """Represent one parsed map graph and its derived route metadata."""

    def __init__(
        self,
        nb_drones: int,
        start_hub: Hub,
        end_hub: Hub,
        hubs: dict[str, Hub],
        connections: list[tuple[str, str, int]],
    ) -> None:
        """Initialize map fields and compute helper structures.

        Args:
            nb_drones: Number of drones to route.
            start_hub: Start hub for all drones.
            end_hub: Destination hub for all drones.
            hubs: Dictionary mapping hub names to hub objects.
            connections: Edge list as ``(hub_a, hub_b, capacity)`` tuples.
        """
        self.nb_drones = nb_drones
        self.start_hub = start_hub
        self.start_hub.current_drones = list(range(1, nb_drones + 1))
        self.end_hub = end_hub
        self.hubs = hubs
        self.connections = connections
        self.__add_connections_to_hubs()
        self.shorter_paths = self.__find_shorter_paths()

    def __str__(self) -> str:
        """Return a compact string summary of the map."""
        return (
            f"MAP :: nb_drones: {self.nb_drones} ; "
            f"start_hub: {self.start_hub} ; "
            f"end_hub: {self.end_hub}"
        )

    def __add_connections_to_hubs(self) -> None:
        """Populate adjacency lists on each hub from the map connection list.
        """
        for conn in self.connections:
            self.hubs[conn[0]].connections_to.append((conn[1], conn[2]))
            self.hubs[conn[1]].connections_to.append((conn[0], conn[2]))

    def get_connection_size(self, h1: str, h2: str) -> int:
        """Get the capacity of a connection between two hubs.

        Args:
            h1: First hub name.
            h2: Second hub name.

        Returns:
            The connection capacity, or ``0`` when no direct connection
            exists.
        """
        for c in self.connections:
            if {c[0], c[1]} == {h1, h2}:
                return c[2]
        return 0

    def __find_shorter_paths(self) -> list[tuple[list[str], int]]:
        """Find short start-to-end paths ordered by travel properties.

        Returns:
            A list of tuples ``(path_without_start, travel_time)``.
        """

        characteristics = {
            "restricted": (2, 0),
            "normal": (1, 0),
            "priority": (1, 1),
            "blocked": (-1, 0),
        }

        class Path:
            """Carry one path exploration state during search."""

            def __init__(self, start: str) -> None:
                """Create a path state rooted at one hub name.

                Args:
                    start: Name of the initial endpoint for this path state.
                """
                self.end = start
                self.travel_time = 0
                self.priorities = 0
                self.path: list[str] = [start]

            @classmethod
            def extend(
                cls, path: "Path", add: str, travel_time: int, prio: int = 0
            ) -> "Path":
                """Return a new path extended from a previous path state.

                Args:
                    path: Existing path state to extend.
                    add: Name of the hub to append.
                    travel_time: Time delta added by this move.
                    prio: Priority-zone score delta for this move.

                Returns:
                    A new ``Path`` instance with updated aggregates.
                """
                res = cls(add)
                res.end = add
                res.travel_time = path.travel_time + travel_time
                res.priorities = path.priorities + prio
                res.path = path.path + [add]
                return res

        def add_path(path: Path) -> None:
            """Insert a path into the exploration queue with ordering rules.

            Args:
                path: Candidate path state to insert.
            """
            for i, current in enumerate(exploring):
                if path.travel_time < current.travel_time or (
                    path.travel_time == current.travel_time
                    and path.priorities > current.priorities
                ):
                    exploring.insert(i, path)
                    return
            exploring.append(path)

        res: list[tuple[list[str], int]] = list()

        exploring: list[Path] = [Path(self.start_hub.name)]
        explored: list[str] = list()

        while exploring != list():
            current_path = exploring.pop(0)
            if current_path.end in explored:
                continue
            if current_path.end == self.end_hub.name:
                res.append((current_path.path[1:], current_path.travel_time))
                continue
            for dest in self.hubs[current_path.end].connections_to:
                if dest[0] in explored:
                    continue
                time_travel, priority = characteristics[
                    self.hubs[dest[0]].type
                ]
                if time_travel == -1:
                    continue
                new_path = Path.extend(
                    current_path, dest[0], time_travel, priority
                )
                add_path(new_path)
                explored.append(current_path.end)

        return res


if __name__ == "__main__":
    pass


#  def __find_shorter_path_bis(self) -> list[str]:

#         exploring: list[tuple[str, list[str], int, int]] = [
#             (self.start_hub.name, list(), 0, 0)
#         ]
#         # first int is travel time,
#         # second int is the number of priority zones traveled
#         explored: dict[str, tuple[list[str], int, int]] = dict()

#         new_exploring: list[tuple[str, list[str], int, int]] = list()
#         while exploring != list():
#             new_exploring = list()
#             for h in exploring:
#                 if h[0] not in explored or (
#                     h[0] in explored
#                     and (
#                         h[2] < explored[h[0]][1]
#                         or (
#                             h[2] == explored[h[0]][1]
#                             and h[3] > explored[h[0]][2]
#                         )
#                     )
#                 ):
#                     explored[h[0]] = (h[1], h[2], h[3])
#                     for dest in self.hubs[h[0]].connections_to:
#                         travel_time = 0
#                         priority_zone = 0
#                         match self.hubs[dest[0]].type:
#                             case "blocked":
#                                 continue
#                             case "restricted":
#                                 travel_time = 2
#                                 priority_zone = 0
#                             case "normal":
#                                 travel_time = 1
#                                 priority_zone = 0
#                             case "priority":
#                                 travel_time = 1
#                                 priority_zone = 1
#                         new_exploring.append(
#                             (
#                                 dest[0],
#                                 h[1] + [h[0]],
#                                 h[2] + travel_time,
#                                 h[3] + priority_zone,
#                             )
#                         )
#             exploring = new_exploring

#         if self.end_hub.name in explored:
#             return explored[self.end_hub.name][0]
#         else:
#             return list()
