from pico2d import *

open_canvas(1280, 720)


img_run = load_image('run.png')
img_attack = load_image('attack.png')
img_jump_attack = load_image('jump_attack.png')
img_spin_attack = load_image('spin_attack.png')
img_damage = load_image('damage.png')

data_run = dict (
    lefts=[15, 112, 204, 291, 377, 472, 561, 648],
    widths=[84, 79, 74, 72, 81, 75, 73, 75]
)

CenterX, CenterY = 640, 110
SCALE = 5.0
frame_gap = 0.06

def play_animation(img, data, CenterX, CenterY, repeat=5, frame_gap=0.06, SCALE=5.0):
    lefts = data['lefts']
    widths = data['widths']

    h = img.h
    aw = sum(widths) / len(widths)

    for _ in range(repeat):
        for l, w in zip(lefts, widths):
            dw = int(w * SCALE)
            dh = int(h * SCALE)
            x = CenterX
            y = int(CenterY + dh / 2)

            clear_canvas()
            img.clip_composite_draw(l, 0, w, h, 0, '', x, y, dw, dh)
            update_canvas()
            delay(frame_gap)
        delay(1.0)
try:
    while True:
        play_animation(img_run, data_run, CenterX, CenterY, repeat=5, frame_gap=frame_gap, SCALE=SCALE)
except KeyboardInterrupt:
    pass
finally:
    close_canvas()
