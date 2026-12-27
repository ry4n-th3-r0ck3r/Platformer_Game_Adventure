from engine.entities.entity import Entity


class LevelTransition(Entity):

    def __init__(
        self,
        x,
        y,
        width,
        height,
        color,
        destination_level,
        spawn_x,
        spawn_y
    ):

        super().__init__(
            x,
            y,
            width,
            height,
            color,
            solid=False
        )

        self.destination_level = destination_level
        self.spawn_x = spawn_x
        self.spawn_y = spawn_y