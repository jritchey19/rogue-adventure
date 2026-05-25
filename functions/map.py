
from functions.rooms import Room

r1 = Room(1,"Main Room","This room is a simple 10x10 area, there is a table in the center of the room with a vase on it.")
r2 = Room(
    2,
    "Kitchen",
    """A brick fireplace, pots hanging in the fire, the smell of a forever soup that has cooked far to long. 
A half ate chunk of moldy bread sits on the table as the light from the outside world dances around the dusty room. 
This room hasn't seen use in some time..."""
)
r3 = Room(3,"Living Room","Two arm chairs surrounding a quaint fireplace, a old rug between them with a old familiar floral pattern; The humble living room, where one would take guests.")
r4 = Room(4,"Bedroom","The humble bedroom of a long past resident. A bed made for two, sheets layed upon the bed waiting for someone to use them again. A simple dresser that held the owners clothes diligently.")
r1.update_connections(e_con=r3.id,w_con=r2.id)
r2.update_connections(e_con=r1.id)
r3.update_connections(n_con=r4.id,w_con=r1.id)
r4.update_connections(s_con=r3.id)

rooms = {
    1: r1,
    2: r2,
    3: r3,
    4: r4
}
