from display import show_random_animal, disappear
from led import red_light_to, red_light_back, blue_light_to, blue_light_back, green_light_to, green_light_back, yellow_light_to, yellow_light_back
from sound import play_sound_red, play_sound_blue, play_sound_green, play_sound_yellow, play_sound_thanks, play_sound_bah
from buttons import play_pressed, stop_pressed, red_pressed, blue_pressed, green_pressed, yellow_pressed
from time import sleep_ms
import random

game_running = False
disappear()

def say_color(color):
    if color == "red":
        play_sound_red()
    elif color == "blue":
        play_sound_blue()
    elif color == "green":
        play_sound_green()
    elif color == "yellow":
        play_sound_yellow()

while True:
    if not game_running:
        if play_pressed():
            game_running = True
            sleep_ms(500)
        else:
            sleep_ms(50)
            continue      

    show_random_animal()
    sleep_ms(2000)

    wanted_color = random.choice(["red", "blue", "green", "yellow"])

    say_color(wanted_color)
    sleep_ms(500)

    correct = False
    while not correct:

        if stop_pressed():
            game_running = False
            disappear()
            break

        if red_pressed():
            red_light_to()              
            if wanted_color == "red":
                play_sound_thanks()
                richtig = True
            else:
                play_sound_bah()      
                red_light_back()  

        # blaue Taste
        elif blue_pressed():
            blue_light_to()
            if wanted_color == "blue":
                play_sound_thanks()
                richtig = True
            else:
                play_sound_bah()
                blue_light_back()

        # gruene Taste
        elif green_pressed():
            green_light_to()
            if wanted_color == "green":
                play_sound_thanks()
                richtig = True
            else:
                play_sound_bah()
                green_light_back()

        # gelbe Taste
        elif yellow_pressed():
            yellow_light_to()
            if wanted_color == "yellow":
                play_sound_thanks()
                richtig = True
            else:
                play_sound_bah()
                yellow_light_back()

    if game_running:
        sleep_ms(1500)
        disappear()
        sleep_ms(800)