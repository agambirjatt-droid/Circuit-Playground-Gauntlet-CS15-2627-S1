"""Task Overview:
Program a spinning rainbow on the NeoPixels. Each NeoPixel should start as a different color. Then the colors should move over by one position every 0.25 seconds.
    - When the switch is True the colors should shift clockwise
    - When the switch is False, the colors should shift counterclockwise
"""
import time
from adafruit_circuitplayground.express import cpx

cpx.pixels.brightness = 0.2

colors = [
    (255, 0, 0),
    (255, 127, 0),
    (255, 255, 0),
    (0, 255, 0),
    (0, 255, 255),
    (0, 0, 255),
    (75, 0, 130),
    (148, 0, 211),
    (255, 0, 127),
    (255, 255, 255)
]

for i in range(10):
    cpx.pixels[i] = colors[i]

while True:
    if cpx.switch:

        last_color = colors.pop()
        colors.insert(0, last_color)

    else:
        first_color = colors.pop(0)
        colors.append(first_color)

    for i in range(10):
        cpx.pixels[i]= colors [i]

    time.sleep(0.25)