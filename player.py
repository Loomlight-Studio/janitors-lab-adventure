from room import Room

class Player:

    def __init__(self, current_room: Room) -> None:
        self.current_room = current_room

    def move(self, direction: str) -> bool:
        if direction in self.current_room.exits:
            self.current_room = self.current_room.exits[direction]
            return True

        return False
