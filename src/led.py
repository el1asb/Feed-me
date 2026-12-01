from machine import Pin
from neopixel import NeoPixel
from time import sleep_ms

level_shift = Pin("D4", Pin.OUT)
level_shift.on()

pixels = NeoPixel(Pin("D5"), 20)
blue = (0, 0, 50)
red = (50, 0, 0)
green = (0, 50, 0)
yellow = (100, 50, 0)

def to_animal(color):
    for index in range(20):
        pixels[index] = color
        pixels.write()
        sleep_ms(150)
        pixels[index] = (0, 0, 0)
        pixels.write()

def back_animal(color):
    for index in range(19, -1, -1):
        pixels[index] = color
        pixels.write()
        sleep_ms(150)
        pixels[index] = (0, 0, 0)
        pixels.write()

def red_light_to():
    to_animal(red)

def red_light_back():
    back_animal(red)

def blue_light_to():
    to_animal(blue)

def blue_light_back():
    back_animal(blue)

def green_light_to():
    to_animal(green)

def green_light_back():
    back_animal(green)


def yellow_light_to():
    to_animal(yellow)

def yellow_light_back():
    back_animal(yellow)