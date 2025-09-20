from pathlib import Path
from pyglet import clock, resource
from pyglet.window import Window
from pyglet.window.key import KeyStateHandler
from pyglet.graphics import Batch
from pyglet.shapes import Rectangle

import pyglet.app


RESOURCES = Path(__file__).parent.parent.resolve() / "resources"


class Game(Window):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.keys = KeyStateHandler()
        self.push_handlers(self.keys)

        self.batch = Batch()

        clock.schedule_interval(self.tick, 1 / 60)

        resource.path = [str(RESOURCES)]
        self.load_resources()

    def load_resources(self):
        self.square = 
        self.square

    def on_draw(self):
        self.clear()
        self.batch.draw()

    def tick(self, dt):
        """Called 60 times per second"""
        self.square.rotation += 1

    @classmethod
    def run(cls, width=1280, height=720):
        window = cls(width, height)

        pyglet.app.run()


if __name__ == '__main__':
    Game.run()