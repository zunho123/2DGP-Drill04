from pico2d import *

open_canvas(1280, 720)
CenterX, CenterY = 640, 110
SCALE = 5.0

img_run = load_image('run.png')
img_attack = load_image('attack.png')
img_jump_attack = load_image('jump_attack.png')
img_spin_attack = load_image('spin_attack.png')
img_damage = load_image('damage.png')

data_run = dict (
    lefts = [],
    widths = []
)

def play_animation():
    pass

while True:
    play_animation()
