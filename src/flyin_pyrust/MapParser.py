#! /usr/bin/env python3
"""Parse textual map definitions into runtime map objects.

The parser validates required keys, hub declarations, and connection options
before constructing a ``Map`` instance.
"""

import sys
from .Map import Map
from .Hub import Hub


class MapParser:
    """Read and validate one map file."""

    def __init__(self, filename: str) -> None:
        """Initialize parser state for one source file.

        Args:
            filename: Path to the map file to parse.
        """
        self.filename = filename
        self.__hubs: dict[str, Hub] = dict()
        self.__connections: list[tuple[str, str, int]] = list()

    def parse(self) -> Map:
        """Parse the configured file and build a map object.

        Returns:
            A validated ``Map`` instance ready for planning.
        """
        file_content = self.__read_file()
        lines = self.__trim_empty_and_comments(file_content)
        if not self.__check_general_format(lines) or len(lines) < 4:
            self.__fail(
                "not at espected format (key: value) - "
                'Keys: "nb_drones", "start_hub", '
                '"end_hub", "hub", "connection"'
            )

        nb_drones = self.__try_getting_nb_drones(lines[0])

        start_name = ""
        end_name = ""
        for ll in lines[1:]:
            if ll[0] in ["h", "s", "e"]:
                hub = Hub.str_to_hub(ll)
                if hub is None:
                    self.__fail(f' "{ll}"')
                else:
                    if hub.name in self.__hubs:
                        self.__fail("redundant hub name ({hub.name})")
                    self.__hubs[hub.name] = hub
                    if ll[0] == "s":
                        if start_name == "":
                            start_name = hub.name
                            hub.max_drones = -1
                        else:
                            self.__fail("can't have several start locations")
                    elif ll[0] == "e":
                        if end_name == "":
                            end_name = hub.name
                            hub.max_drones = -1
                        else:
                            self.__fail("can't have several end locations")
            elif ll[0] == "c":
                self.__connections.append(
                    self.__try_making_connection(ll, self.__hubs)
                )
            else:
                self.__fail("redundant nb_drones line")

        if start_name == "":
            self.__fail("Missing start_hub line")
        if end_name == "":
            self.__fail("Missing end_hub line")

        return Map(
            nb_drones,
            self.__hubs[start_name],
            self.__hubs[end_name],
            self.__hubs,
            self.__connections,
        )

    def __fail(self, msg: str) -> None:
        """Abort parsing with a formatted error message.

        Args:
            msg: Error text describing the parsing failure.
        """
        print("Error in map file: " + msg, file=sys.stderr)
        exit(1)

    def __read_file(self) -> str:
        """Read and return raw file contents.

        Returns:
            The full text content of the map file.
        """
        try:
            with open(self.filename) as f:
                return f.read()
        except FileNotFoundError:
            self.__fail(f"Map file not found ({self.filename})")
            return ""

    def __trim_empty_and_comments(self, src: str) -> list[str]:
        """Drop blank and commented lines from raw map content.

        Args:
            src: Raw map file content.

        Returns:
            Significant lines with trailing inline comments removed.
        """
        res: list[str] = list()
        for ll in src.splitlines():
            words = ll.split()
            if len(words) != 0 and words[0][0] != "#":
                res.append(ll.split("#")[0])
        return res

    def __check_general_format(self, lines: list[str]) -> bool:
        """Check whether each line starts with a supported key.

        Args:
            lines: Candidate map lines after comment trimming.

        Returns:
            ``True`` when all lines follow the expected keyed format.
        """
        valid_keys = [
            "nb_drones:",
            "start_hub:",
            "end_hub:",
            "hub:",
            "connection:",
        ]
        for ll in lines:
            words = ll.split()
            if len(words) == 1 or words[0] not in valid_keys:
                return False
        return True

    def __try_getting_nb_drones(self, s: str) -> int:
        """Parse and validate the ``nb_drones`` declaration line.

        Args:
            s: First line of the map file.

        Returns:
            Number of drones when valid.
        """
        words = s.split()
        if len(words) != 2 or words[0] != "nb_drones:":
            self.__fail("1st line (expects nb_drones: int)")
        try:
            n = int(words[1])
            if n < 0:
                self.__fail("expects nb_drones >=0 )")
            if n == 0:
                print("Nothing to do since there is no Drone..")
                exit(0)
            return n
        except ValueError:
            self.__fail("expects nb_drones: int)")
            return 0

    def __try_making_connection(
        self, s: str, hubs: dict[str, Hub]
    ) -> tuple[str, str, int]:
        """Parse a single connection declaration.

        Args:
            s: Raw ``connection:`` line.
            hubs: Known hubs indexed by name.

        Returns:
            Connection tuple ``(from_hub, to_hub, max_link_capacity)``.
        """

        words = s.split()
        from_to = words[1].split("-")

        if len(from_to) != 2:
            self.__fail(f'connection must be "[from]-[to]" ({words[1]})')

        c_list = [{c[0], c[1]} for c in self.__connections]
        if {from_to[0], from_to[1]} in c_list:
            self.__fail(f"redundant connection ({from_to})")

        for i in [0, 1]:
            if from_to[i] not in self.__hubs:
                self.__fail(f"zone {from_to[i]} not defined yet ({s})")

        options: dict[str, str] = dict()
        if len(words) > 2:
            if words[2][0] != "[" or words[-1][-1] != "]":
                self.__fail(f"options must be enclosed with brackets ({s})")
            words[2] = words[2][1:]
            words[-1] = words[-1][:-1]
        for i in range(2, len(words)):
            splt = words[i].split("=")
            if len(splt) != 2:
                self.__fail(f"Wrong option {words[i]}")
            options[splt[0]] = splt[1]

        capacity = 1

        if "max_link_capacity" in options:
            try:
                capacity = int(options["max_link_capacity"])
                if capacity < 1:
                    self.__fail(f"max_link_capacity must be > 0 ({s})")
            except ValueError:
                self.__fail(f"max_drones is not a number ({s})")

        return (from_to[0], from_to[1], capacity)


if __name__ == "__main__":
    filename = "../../testmap.txt"
    m = MapParser(filename).parse()
    # md = MapDisplayer(m)
    # md.travel_anim([m.connections[0], m.connections[1], m.connections[2]])
    # print(m.shorter_paths)
    # m.print_to_terminal()
    # m.travel_anim([m.connections[0], m.connections[1], m.connections[2]])
    # m.print_with_connections()
