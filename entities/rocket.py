class Rocket():
    def __init__(self, x, y, velocity_x, velocity_y):
        self.x = x
        self.y = y
        self.velocity_x = 0
        self.velocity_y = 100

    def move_left(self):
        self.velocity_x = -50

    def move_right(self):
        self.velocity_x = +50

    def update(self, dt):
        self.x += self.velocity_x * dt
        self.y += self.velocity_y * dt

    def stop_horizontal():
        pass