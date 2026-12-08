stand = img("""
    . . . . . . . . . . . . . 5 . .
    . . . . . . . . . . . 3 5 . . .
    . . . . . . . . . 3 3 3 1 . . .
    . . . . . . . . . 3 1 1 f 1 . .
    . . . . . . . . 3 3 1 1 1 1 1 .
    . . . . . . . 3 3 1 1 1 1 1 . .
    . 3 3 3 . . . 3 3 1 1 1 . . . .
    3 3 3 1 1 1 1 3 1 1 1 1 . . . .
    3 3 1 1 1 1 1 1 1 1 1 1 . . . .
    3 1 1 1 1 1 1 1 1 1 1 . . . . .
    . 1 1 1 1 1 1 1 . 1 1 . . . . .
    . . 1 1 . . . . . 1 1 . . . . .
    . . 1 1 . . . . . 1 1 . . . . .
    . . 1 1 . . . . . 1 1 . . . . .
    . . 1 1 . . . . . 1 1 . . . . .
    . . f f . . . . . f f . . . . .
    """)
step = img("""
    . . . . . . . . . . . . . 5 . .
    . . . . . . . . . . 3 3 5 . . .
    . . . . . . . . . 3 3 1 1 . . .
    . . . . . . . . 3 3 1 1 f 1 . .
    . . . . . . . 3 3 3 1 1 1 1 1 .
    . 3 3 3 . . . 3 3 1 1 1 1 1 . .
    3 3 3 3 3 . . 3 3 1 1 1 1 . . .
    3 3 1 1 1 1 1 1 1 1 1 1 1 . . .
    3 3 1 1 1 1 1 1 1 1 1 1 . . . .
    3 1 1 1 1 1 1 1 1 1 1 1 . . . .
    . 1 1 1 1 1 1 . . 1 1 1 . . . .
    . 1 1 1 1 1 1 . . 1 1 1 . . . .
    1 1 1 1 . . . . . . 1 1 1 . . .
    1 1 1 . . . . . . . 1 1 1 . . .
    1 1 1 . . . . . . . . 1 1 . . .
    f f . . . . . . . . . f f . . .
    """)
stand_left = stand.clone()
stand_left.flip_x()
step_left = step.clone()
step_left.flip_x()
 
scene.set_background_color(9)
unicorn = sprites.create(stand, SpriteKind.player)
unicorn.ay = 350
unicorn.set_stay_in_screen(True)
controller.move_sprite(unicorn, 80, 0)
 
def jump():
    if unicorn.bottom >= 110:
        unicorn.vy = -150
controller.A.on_event(ControllerButtonEvent.PRESSED, jump)
controller.up.on_event(ControllerButtonEvent.PRESSED, jump)
 
def land():
    if unicorn.bottom >= 110 and unicorn.vy >= 0:
        unicorn.bottom = 110
        unicorn.vy = 0
game.on_update(land)
 
def walk_right():
    animation.run_image_animation(unicorn, [step, stand], 250, True)
controller.right.on_event(ControllerButtonEvent.PRESSED, walk_right)
 
def walk_left():
    animation.run_image_animation(unicorn, [step_left, stand_left], 250, True)
controller.left.on_event(ControllerButtonEvent.PRESSED, walk_left)
 
def stop_right():
    animation.stop_animation(animation.AnimationTypes.ALL, unicorn)
    unicorn.set_image(stand)
controller.right.on_event(ControllerButtonEvent.RELEASED, stop_right)
 
def stop_left():
    animation.stop_animation(animation.AnimationTypes.ALL, unicorn)
    unicorn.set_image(stand_left)
controller.left.on_event(ControllerButtonEvent.RELEASED, stop_left)
 
sound_on = 1
 
def mute():
    global sound_on
    sound_on = 1 - sound_on
controller.B.on_event(ControllerButtonEvent.PRESSED, mute)
 
def key(note: number, length: number, volume: number):
    return music.create_sound_effect(WaveShape.TRIANGLE, note, note, volume * sound_on, 0, length, SoundExpressionEffect.NONE, InterpolationCurve.LOGARITHMIC)
 
def play_bar(bass: number, a: number, b: number, c: number):
    music.play(key(bass, 1500, 180), music.PlaybackMode.IN_BACKGROUND)
    music.play(key(a, 300, 255), music.PlaybackMode.UNTIL_DONE)
    music.play(key(b, 300, 200), music.PlaybackMode.UNTIL_DONE)
    music.play(key(c, 200, 220), music.PlaybackMode.UNTIL_DONE)
    music.play(key(b, 400, 200), music.PlaybackMode.UNTIL_DONE)
    music.play(key(a * 2, 400, 160), music.PlaybackMode.UNTIL_DONE)
 
def play_song():
    play_bar(131, 330, 392, 523)
    play_bar(110, 330, 440, 523)
    play_bar(175, 349, 440, 523)
    play_bar(196, 294, 392, 494)
forever(play_song)
 