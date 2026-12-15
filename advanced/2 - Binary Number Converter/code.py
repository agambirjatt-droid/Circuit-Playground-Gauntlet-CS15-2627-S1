"""Task Overview:
Your Circuit Playground will represent binary numbers using the NeoPixels and then print the converted value as a base 10 number to the terminal.
    - 0 will be represented by a blank NeoPixel
    - 1 will be represented by a white NeoPixel
    - The Circuit Playground will start blank, waiting for input.
Starting from pixel 0, the circuit playground will do the following:
    - When Button A is pressed, the next NeoPixel will be a 0.
    - When Button B is pressed, the next NeoPixel will be a 1.
    - When all 10 values have been assigned, convert the number to base 10 and print it to the terminal

If you have a binary number stored as a string, such as this:
"1011010010"

You can convert it to a decimal value like this:
value = int("1011010010", 2)
"""

from adafruit_circuitplayground.express import cpx

cpx.pixels.brightness = 0.2

binary_number = ""
pixel_count = 0

cpx.pixels.fill((0,0,0))

while pixel_count < 10:
    if cpx.button_a:
        binary_number += "0"
        cpx.pixels[pixel_count] = (0,0,0)
        pixel_count += 1

        while cpx.button_a:
            pass
    elif cpx.button_b:
        binary_number += "1"
        cpx.pixels[pixel_count] = (255, 255, 255)
        pixel_count += 1

        while cpx.button_b:
            pass

decimal_value = int(binary_number,2)

print("the binary number is the following,", binary_number)
print("the decimal value is --->", decimal_value)

while True:
    pass