from pico2d import *

open_canvas()

grass = load_image('grass.png')
character = load_image('character_running.png')

lefts  = [8, 73, 132, 184, 237, 302, 361, 413]
widths = [58, 53, 45, 46, 58, 52, 45, 45]
bottom = 7
height = 60

frame = 0
for x in range(0, 800, 10):
    clear_canvas()
    grass.draw(400, 30)
    character.clip_draw(lefts[frame], bottom, widths[frame], height, x, 90)
    update_canvas()
    frame = (frame + 1) % len(lefts)
    delay(0.05)

close_canvas()
