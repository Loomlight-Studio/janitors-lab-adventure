from room import Room

storage_room = Room(
    "Storage Room",
    "A small room filled with cleaning supplies and worn equipment. "
    "Your cleaning cart stands beside a shelf. "
    "A dim emergency light flickers above the door."
)
service_hall = Room(
    "Service Hall",
    "A narrow concrete corridor. The ventilation has stopped, "
    "and the air feels unusually warm. "
    "Somewhere behind the walls, you hear a faint metallic noise."
)
elevator_hall = Room(
    "Elevator Hall",
    "Heavy elevator doors stand closed. "
    "The control panel is dark. "
    "The floor indicator still reads B7."
)

storage_room.add_exit("north", service_hall)

service_hall.add_exit("south", storage_room)
service_hall.add_exit("east", elevator_hall)

elevator_hall.add_exit("west", service_hall)
