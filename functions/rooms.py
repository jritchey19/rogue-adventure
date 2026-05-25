
class Room:
    def __init__(
        self,
        id: str,
        name: str,
        desc: str,
        loot: list[int] = None,
        mob: list[int] = None
    ) -> None:
        self.id = id
        self.name = name
        self.desc = desc
        self.n_con = None
        self.s_con = None
        self.e_con = None
        self.w_con = None
        self.loot = loot
        self.mob = mob

    def update_connections(self, n_con: int = None, s_con: int = None, e_con: int = None, w_con: int = None) -> None:
        if n_con:
            self.n_con = n_con
        if s_con:
            self.s_con = s_con
        if e_con:
            self.e_con = e_con
        if w_con:
            self.w_con = w_con
    def get_room(self):
        print(f"Room: {self.name}\nDescription:\n{'=' * 25}\n{self.desc}")

    def has_connection(self, conn: str) -> bool:
        match conn:
            case "n_con":
                if self.n_con:
                    return True
            case "s_con":
                if self.s_con:
                    return True
            case "e_con":
                if self.e_con:
                    return True
            case "w_con":
                if self.w_con:
                    return True
            case _:
                return False
        
        return False
