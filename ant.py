from pyglet.shapes import Rectangle


class Ant:
    def __init__(self, x, y, batch=None):
        self.rect = Rectangle(x=x, y=y, width=2, height=4, color=(132, 66, 22), batch=batch)
        self.rect.anchor_position = (self.rect.width // 2, self.rect.height // 2)

        self.batch = batch

    @property
    def x(self):
        return self.rect.x
    
    @x.setter
    def x(self, value):
        self.rect.x = value

    @property
    def y(self):
        return self.rect.y
    
    @y.setter
    def y(self, value):
        self.rect.y = value

