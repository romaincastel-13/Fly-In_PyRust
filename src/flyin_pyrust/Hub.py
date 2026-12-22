"""Represent hubs and parse hub declarations from map files.

The :class:`Hub` class stores per-location metadata and connectivity
information used by planning and display components.
"""

from typing import Self
import sys


class Hub:
    """Model one map hub with constraints and outgoing connections."""

    def __init__(self, name: str, coord: tuple[int, int]) -> None:
        """Initialize a hub with default zone and capacity settings.

        Args:
            name: Hub identifier used in map declarations.
            coord: Hub coordinates in display-space units.
        """
        self.name = name
        self.coord = coord
        self.max_drones: int = 1  # becomes -1 if start or end (i.e infinite)
        self.type: str = "normal"
        self.color: str = "none"
        self.current_drones: list[int] = list()
        self.connections_to: list[tuple[str, int]] = list()

    def __str__(self) -> str:
        return f"Hub ['{self.name}' {self.coord}]"

    @classmethod
    def str_to_hub(cls, s: str) -> Self | None:
        """Parse a hub declaration string.

        Args:
            s: Raw line that starts with ``start_hub:``, ``end_hub:``, or
                ``hub:``.

        Returns:
            A ``Hub`` instance when parsing succeeds, otherwise ``None``.
        """

        words = s.split()
        if len(words) < 4:
            print("incomplete line", file=sys.stderr)
            return None
        valid_keys = ["start_hub:", "end_hub:", "hub:"]
        if words[0] not in valid_keys:
            print(f"invalid key ({words[0]})", file=sys.stderr)
            return None
        try:
            x = int(words[2])
            y = int(words[3])
            if x < 0 or y < 0:
                print("Hub coordinates must be positive", file=sys.stderr)
                return None
        except ValueError:
            print("Hub coordinates must be integer", file=sys.stderr)
            return None
        options: dict[str, str] = dict()
        if len(words) > 4:
            if words[4][0] != "[" or words[-1][-1] != "]":
                print("Hub options must be bracket-enclosed", file=sys.stderr)
                return None
            words[4] = words[4][1:]
            words[-1] = words[-1][:-1]
        for i in range(4, len(words)):
            splt = words[i].split("=")
            if len(splt) != 2:
                print(f"Wrong option {words[i]}", file=sys.stderr)
                return None
            options[splt[0]] = splt[1]

        hub = cls(words[1], (x, y))
        if "zone" in options:
            if options["zone"] in [
                "normal",
                "blocked",
                "restricted",
                "priority",
            ]:
                hub.type = options["zone"]
            else:
                print(f"Wrong zone type ({s})", file=sys.stderr)
                return None
        if "color" in options:
            hub.color = options["color"]
        if "max_drones" in options:
            try:
                hub.max_drones = int(options["max_drones"])
                if hub.max_drones < 1:
                    print(f"max_drones must be > 0 ({s})", file=sys.stderr)
                    return None
            except ValueError:
                print(f"max_drones is not a number ({s})", file=sys.stderr)
                return None

        return hub
