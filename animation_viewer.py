from pico2d import *

open_canvas(1280, 720)


img_run = load_image('run.png')
img_attack = load_image('attack.png')
img_jump_attack = load_image('jump_attack.png')
img_spin_attack = load_image('spin_attack.png')
img_damage = load_image('damage.png')

data_run = dict (
    lefts=[],
    widths=[]
)

CenterX, CenterY = 640, 110
SCALE = 5.0
frame_gap = 0.06

def play_animation(img, data, CenterX, CenterY, repeat=5, frame_gap=0.6, SCALE=5.0):
    lefts = data['lefts']
    widths = data['widths']

    h = img.h
    aw = sum(widths) / len(widths)

    for _ in range(repeat):
        for l, w in zip(lefts, widths):
            dw = int(w * SCALE)
            dh = int(h * SCALE)

            clear_canvas()

            update_canvas()
            delay(frame_gap)
        delay(1.0)

while True:
    play_animation(img_run, data_run, CenterX, CenterY, repeat=5, frame_gap=frame_gap, SCALE=SCALE)
