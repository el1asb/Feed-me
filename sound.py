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
player.volume = 60 # Volume in percent 0 - 100

def play_sound_red:
  player.play_track(1, 1)
  player.pause()

def play_sound_blue:
  player.play_track(1, 2)
  player.pause()

def play_sound_green:
  player.play_track(1, 3)
  player.pause()

def play_sound_yellow:
  player.play_track(1, 3)
  player.pause()

player.play() # Play the current / first track, resume playing

player.next_track()
sleep(5)
player.play_track(2, 1) # Play track 1 from folder 2
sleep(5)
player.pause()
