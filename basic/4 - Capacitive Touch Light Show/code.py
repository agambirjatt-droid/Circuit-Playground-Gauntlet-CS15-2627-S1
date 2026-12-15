"""Task Overview:
Whenever user touches a capacitive
    - The associated NeoPixel turns on or off, switching between its current state.
    - The associated NeoPixels are as follows:
        - A1 - 5, 6
        - A2 - 7, 8
        - A3 - 9
        - A4 - 0
        - A5 - 1, 2
        - A6 - 3
        - A7 - 4
"""

from adafruit_circuitplayground.express import cpx

cpx.pixels.brightness = 0.2

pixel_states = [False] * 10

previous_touches = [False] * 7

while True:
    current_touches = [
        cpx.touch_A1,
        cpx.touch_A2,
        cpx.touch_A3,
        cpx.touch_A4,
        cpx.touch_A5,
        cpx.touch_A6,
        cpx.touch_A7
    ]

    if current_touches[0] and not previous_touches[0]:
        pixel_states[5] = not pixel_states[5]
        pixel_states[6] = not pixel_states[6]


    if current_touches[1] and not previous_touches[1]:
        pixel_states[7] = not pixel_states[7]
        pixel_states[8] = not pixel_states[8]

    if current_touches[2] and not previous_touches[2]:
        pixel_states[9] = not pixel_states[9]


    if current_touches[3] and not previous_touches[3]:
        pixel_states[0] = not pixel_states[0]

    if current_touches[4] and not previous_touches[4]:
        pixel_states[1] = not pixel_states[1]
        pixel_states[2] = not pixel_states[2]

    if current_touches[5] and not previous_touches[5]:
        pixel_states[3] = not pixel_states[3]

    if current_touches[6] and not previous_touches[6]:
        pixel_states[4] = not pixel_states[4]


    previous_touches = current_touches

    for i in range(10):
        if pixel_states[i]:
            cpx.pixels[i] = (255,255,255)
        else:
            cpx.pixels[i] = (0,0,0)
