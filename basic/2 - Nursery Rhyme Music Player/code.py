"""Task Overview:
Whenever user presses either the A or B buttons:
    - A tune for a nursery rhyme of your choice plays note by note using play_tone()
    - You may look up the notes needed for this to work.
    - Additionally, you may choose to play a different, non-nursery rhyme song. It just so happens that nursery rhymes are typically short and simple.
"""
import time
from adafruit_circuitplayground.express import cpx

cpx.pixels.brightness = 0.2

melody = [
    523, 523, 784, 784, 880, 880, 784,
    698, 698, 659, 659, 587, 587, 523,
    784, 784, 698, 698, 659, 659, 587,
    784, 784, 698, 698, 659, 659, 587,
    523, 523, 784, 784, 880, 880, 784,
    698, 698, 659, 659, 587, 587, 523
]

while True:

    if cpx.button_a or cpx.button_b:

        for frequency in melody:
            cpx.play_tone(frequency, 0.3)
            time.sleep(0.1)

        while cpx.button_a or cpx.button_b:
            pass
