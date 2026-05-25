
from functions.rooms import Room
class Player():
    def __init__(self, room: Room, items: dict[int, int]={}, equipment: dict[int, int]={}) -> None:
        self.room = room
        self.items = items
        self.equipment = equipment

    def set_room(self, room: Room) -> None:
        self.room = room

