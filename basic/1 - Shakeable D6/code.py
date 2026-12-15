"""Task Overview:
Whenever user shakes the Circuit Playground Express:
    - A random integer is chosen between 1-6.
    - The Circuit Playground Express lights up that many NeoPixels in a color of your choice.
"""


import random
from adafruit_circuitplayground.express import cpx

cpx.pixels.brightness = 0.2

dice_color = (0,0,255)

while True:
    if cpx.shake():

        dice_number = random.randint(1,6)
        cpx.pixels.fill((0,0,0))

        for i in range (dice_number):
            cpx.pixels[i] = dice_color

        print(" You have rolled the following:", dice_number)

