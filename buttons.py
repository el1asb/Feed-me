from machine import Pin

red_button = Pin("D2", Pin.IN)
blue_button = Pin("D3", Pin.IN)
green_button = Pin("D6", Pin.IN)
yellow_button = Pin("D7", Pin.IN)
play_button = Pin("D10", Pin.IN)
stop_button = Pin("D11", Pin.IN)

pressed = 1

def red_pressed():
    return red_button.value() == pressed

def blue_pressed():
    return blue_button.value() == pressed

def green_pressed():
    return green_button.value() == pressed

def yellow_pressed():
    return yellow_button.value() == pressed

def play_pressed():
    return play_button.value() == pressed

def stop_pressed():
    return stop_button.value() == pressed
