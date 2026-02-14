import machine
import ssd1306


# Pins
SCL_PIN = 6
SDA_PIN = 5

i2c = machine.SoftI2C(
    scl=machine.Pin(SCL_PIN),
    sda=machine.Pin(SDA_PIN),
    freq=400000
)

# Physical panel is 0.42in
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

WIN_W, WIN_H = 72, 40
XOFF, YOFF = 27, 24   # screen is offset for some reason

def reset_screen():  #clears OLED. fixes stuck pixels
    oled.fill(0)
    oled.show()

def draw_in_window(text, x, y):
    oled.text(text, XOFF + x, YOFF + y)

# demo
reset_screen() #call to fix stuck pixels
draw_in_window("Y = 0", 0, 0)
draw_in_window("Y = 10", 0, 10)
draw_in_window("Y = 20", 0, 20)
draw_in_window("Y = 30", 0, 30)
oled.show()

