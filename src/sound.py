from time import sleep
from machine import UART, Pin
from dfplayer import DFPlayer

# 01
## 001 -> red food
## 002 -> blue food
## 003 -> green food
## 004 -> yellow food
# 02
## 001 -> thanks
## 002 -> bäähh

uart = UART(0, tx=Pin("TX"), rx=Pin("RX"))
player = DFPlayer(uart)
player.volume = 100 # Volume in percent 0 - 100

def play_sound_red():
    player.play_track(1, 1)
    print("Playing sound: red food")

def play_sound_blue():
    player.play_track(1, 2)
    print("Playing sound: blue food")

def play_sound_green():
    player.play_track(1, 3)
    print("Playing sound: green food")

def play_sound_yellow():
    player.play_track(1, 4)
    print("Playing sound: yellow food")

def play_sound_thanks():
    player.play_track(2, 1)
    print("Playing sound: thanks")

def play_sound_bah():
    player.play_track(2, 2)
    print("Playing sound: bäähh")