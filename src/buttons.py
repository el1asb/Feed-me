# buttons.py – Taster ueber die mp_button-Library (Callback + Entprellung).
#
# Board: Arduino Nano ESP32. Taster active-low: sie ruhen auf HIGH (Pull-Up),
# ein Druck zieht auf LOW -> rest_state = True.
# Falls ein Taster umgekehrt verdrahtet ist (Druck = HIGH): rest_state auf False.

from mp_button import Button
from machine import Pin

# --- Pins der 6 Taster ---
red_pin = Pin("D11", Pin.IN, Pin.PULL_UP)
blue_pin = Pin("D10", Pin.IN, Pin.PULL_UP)
green_pin = Pin("D12", Pin.IN, Pin.PULL_UP)
yellow_pin = Pin("D7", Pin.IN, Pin.PULL_UP)
play_pin = Pin("A1", Pin.IN, Pin.PULL_UP)
stop_pin = Pin("A2", Pin.IN, Pin.PULL_UP)

rest_state = True   # Druck = LOW

# --- Merker: True, sobald eine Taste frisch gedrueckt wurde (ein Ereignis pro Druck) ---
red_flag = False
blue_flag = False
green_flag = False
yellow_flag = False
play_flag = False
stop_flag = False

# --- Callbacks: feuern EINMAL pro Druck (PRESSED), setzen den Merker + geben eine Meldung aus ---
def on_red(pin, event):
    global red_flag
    if event == Button.PRESSED:
        print("Red button pressed")
        red_flag = True

def on_blue(pin, event):
    global blue_flag
    if event == Button.PRESSED:
        print("Blue button pressed")
        blue_flag = True

def on_green(pin, event):
    global green_flag
    if event == Button.PRESSED:
        print("Green button pressed")
        green_flag = True

def on_yellow(pin, event):
    global yellow_flag
    if event == Button.PRESSED:
        print("Yellow button pressed")
        yellow_flag = True

def on_play(pin, event):
    global play_flag
    if event == Button.PRESSED:
        print("Play button pressed")
        play_flag = True

def on_stop(pin, event):
    global stop_flag
    if event == Button.PRESSED:
        print("Stop button pressed")
        stop_flag = True

# --- die 6 Button-Objekte erstellen ---
red_button = Button(red_pin, rest_state, on_red)
blue_button = Button(blue_pin, rest_state, on_blue)
green_button = Button(green_pin, rest_state, on_green)
yellow_button = Button(yellow_pin, rest_state, on_yellow)
play_button = Button(play_pin, rest_state, on_play)
stop_button = Button(stop_pin, rest_state, on_stop)

# --- im Hauptloop aufrufen: aktualisiert alle Taster (noetig fuer Entprellung + Callbacks) ---
def update_all():
    red_button.update()
    blue_button.update()
    green_button.update()
    yellow_button.update()
    play_button.update()
    stop_button.update()

# --- Abfragen: True GENAU EINMAL pro Druck (danach wieder False, bis erneut gedrueckt) ---
def red_pressed():
    global red_flag
    if red_flag:
        red_flag = False
        return True
    return False

def blue_pressed():
    global blue_flag
    if blue_flag:
        blue_flag = False
        return True
    return False

def green_pressed():
    global green_flag
    if green_flag:
        green_flag = False
        return True
    return False

def yellow_pressed():
    global yellow_flag
    if yellow_flag:
        yellow_flag = False
        return True
    return False

def play_pressed():
    global play_flag
    if play_flag:
        play_flag = False
        return True
    return False

def stop_pressed():
    global stop_flag
    if stop_flag:
        stop_flag = False
        return True
    return False
