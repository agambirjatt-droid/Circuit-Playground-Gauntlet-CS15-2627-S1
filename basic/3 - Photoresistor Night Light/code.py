"""Task Overview:
Whenever the light detected by the Circuit Playground Express drops below a certain threshold:
    - The NeoPixels light up.

Whenever the light detected rises above a certain threshold:
    - The NeoPixels turn off.
You may choose the threshold value so that the program works in an expected way.
"""

from adafruit_circuitplayground.express import cpx

cpx.pixels.brightness = 0.2

threshold = 50

while True:

    light_level = cpx.light

    if light_level < threshold:
        cpx.pixels.fill((255, 255, 255))

    else:
        cpx.pixels.fill((0,0,0))