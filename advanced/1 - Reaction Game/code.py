"""Task Overview:
Create a reaction game that can be played with 2 players. One player will be "Red" and the other "Blue". Red will have the Button A and Blue will have Button B. When the NeoPixels all turn white, the player who presses their button first wins. If a player presses early, they lose. The events in the game should carry out as below:
    - At the start of the game, NeoPixels 0-4 will be red and NeoPixels 5-9 should be blue.
    - The game should wait for a random number of seconds and then turn the NeoPixels all white (do not use sleep as it will not catch if someone pressed early)
    - If someone pressed early, they lose and their opponent wins.
    - If nobody pressed early, the person who pressed first after the lights turned white wins.
    - Display the color of the winner on all the NeoPixels
    - Include a sound when showing the winner.
"""

import time
import random
from adafruit_circuitplayground.express import cpx

cpx.pixels.brightness = 0.2
red = (255, 0, 0)
blue = (0, 0, 255)
white = (255, 255, 255)

while True:
    for i in range(5):
        cpx.pixels[i] = red
    for i in range(5, 10):
        cpx.pixels[i] = blue

    print("get ready quickly")

    while cpx.button_a or cpx.button_b:
        pass

    wait_time = random.uniform(2, 5)
    start_time = time.monotonic()

    winner = None

    while time.monotonic() - start_time < wait_time:
        if cpx.button_a:
            winner = "blue"
            break

        if cpx.button_b:
            winner = "red"
            break

    if winner is None:
        cpx.pixels.fill(white)
        print("starting noW!")

        while winner is None:
            if cpx.button_a:
                winner = "red"

            elif cpx.button_b:
                winner = "blue"

    if winner == "red":
        cpx.pixels.fill(red)
        print(" Red has won the  game.")
    else:
        cpx.pixels.fill(blue)
        print("blue has won the game")

    cpx.play_tone(440, 0.5)

    while cpx.button_a or cpx.button_b:
        pass

    time.sleep(1)