from display import show_random_animal, disappear
from led import red_light_to, red_light_back, blue_light_to, blue_light_back, green_light_to, green_light_back, yellow_light_to, yellow_light_back
from sound import play_sound_red, play_sound_blue, play_sound_green, play_sound_yellow, play_sound_thanks, play_sound_bah
from buttons import update_all, play_pressed, stop_pressed, red_pressed, blue_pressed, green_pressed, yellow_pressed
from time import sleep_ms
import random

game_running = False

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
        update_all()
        if play_pressed():
            game_running = True
            sleep_ms(500)
        else:
            sleep_ms(50)
            continue

    show_random_animal()
    sleep_ms(500)

    wanted_color = random.choice(["red", "blue", "green", "yellow"])

    print("Wanted color:", wanted_color)
    say_color(wanted_color)
    sleep_ms(500)

    correct = False
    while not correct:
        update_all()

        if stop_pressed():
            game_running = False
            disappear()
            break

        if red_pressed():
            red_light_to()              
            if wanted_color == "red":
                play_sound_thanks()
                correct = True
            else:
                play_sound_bah()
                sleep_ms(1000)      
                red_light_back()  

        elif blue_pressed():
            blue_light_to()
            if wanted_color == "blue":
                play_sound_thanks()
                correct = True
            else:
                play_sound_bah()
                sleep_ms(1000)  
                blue_light_back()

        elif green_pressed():
            green_light_to()
            if wanted_color == "green":
                play_sound_thanks()
                correct = True
            else:
                play_sound_bah()
                sleep_ms(1000)
                green_light_back()

        elif yellow_pressed():
            yellow_light_to()
            if wanted_color == "yellow":
                play_sound_thanks()
                correct = True
            else:
                play_sound_bah()
                sleep_ms(1000)
                yellow_light_back()

    if game_running:
        sleep_ms(1500)
        disappear()
        sleep_ms(800)