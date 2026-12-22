class Room:

    def __init__(self, name: str, description: str) -> None:
        self.name = name
        self.description = description
        self.exits: dict[str, Room] = {}

    def add_exit(self, direction: str, room: Room) -> None:
        self.exits[direction] = room
