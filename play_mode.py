import random
from pico2d import *

import game_framework
import game_world

from boy import Boy
from game_world import add_collision_pair
from grass import Grass
from ball import Ball
from zombie import Zombie

boy = None

def handle_events():
    event_list = get_events()
    for event in event_list:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            game_framework.quit()
        else:
            boy.handle_event(event)

def init():
    global boy

    zombies = [Zombie() for _ in range(4)]
    game_world.add_objects(zombies, 1)

     #바닥에 풀 배치
    grass = Grass()
    game_world.add_object(grass, 0)
    game_world.add_collision_pair('grass:ball', grass,None)

    boy = Boy()
    game_world.add_object(boy, 1)

    #바닥에 공 배치
    global balls
    balls = [Ball(random.randint(300,1600), 60, 0) for _ in range(30)]
    game_world.add_objects(balls,1)

    # 충돌 검사가 필요한 페어를 등록
    game_world.add_collision_pair('boy:ball', boy, None)
    for ball in balls:
        game_world.add_collision_pair('boy:ball',None,ball)
    for zombie in zombies:
        game_world.add_collision_pair('zombie:ball',zombie, None)
        for ball in balls:
            game_world.add_collision_pair('zombie:ball',None,ball)

    add_collision_pair('boy:zombie', boy, None)
    for zombie in zombies:
        add_collision_pair('boy:zombie', None, zombie)


def update():
    game_world.update()
        #모든 객체가 업데이트가 끝나서 그에 따른 충돌 검사 필요
    game_world.handle_collision()


def draw():
    clear_canvas()
    game_world.render()
    update_canvas()


def finish():
    game_world.clear()

def pause(): pass
def resume(): pass

