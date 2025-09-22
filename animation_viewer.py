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

data_attack = dict (
    lefts  =[16,81,179,310,403,488,572,657,772,886],
    widths =[64,89,122,85,82,63,73,107,105,90]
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

try:
    actions = [
        (img_run,    data_run,    frame_gap),
        (img_attack, data_attack, frame_gap),
    ]
    while True:
        for img, meta, FG in actions:
            play_animation(img, meta, CenterX, CenterY, repeat=5, frame_gap = FG, SCALE=SCALE)
            delay(1.0)
except KeyboardInterrupt:
    pass
finally:
    close_canvas()
