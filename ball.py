from pico2d import *
import game_world
import game_framework
import random
import common

class Ball:
    image = None

    def __init__(self, x = None, y = None, face_dir = None):
        if Ball.image == None:
            Ball.image = load_image('ball21x21.png')
        self.x = x
        self.y = y
        self.face_dir = face_dir

    def draw(self):
        sx, sy = self.x - common.court.window_left, self.y - common.court.window_bottom
        self.image.draw(sx, sy)
        draw_rectangle(*self.get_bb())

    def update(self):
        pass

    def get_bb(self):
        sx, sy = self.x - common.court.window_left, self.y - common.court.window_bottom
        return sx - 10, sy - 10, sx + 10, sy + 10

    def handle_collision(self, group, other):
        match group:
            case 'boy:ball':
                game_world.remove_object(self)
            case 'zombie:ball':
                game_world.remove_object(self)