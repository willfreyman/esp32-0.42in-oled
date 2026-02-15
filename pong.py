import machine
import ssd1306
import time
import math
import random

# Pins ///////////////////////////////////////////////////////////
SCL_PIN = 6
SDA_PIN = 5

i2c = machine.SoftI2C(
    scl=machine.Pin(SCL_PIN),
    sda=machine.Pin(SDA_PIN),
    freq=400000
)

oled = ssd1306.SSD1306_I2C(128, 64, i2c)

# Window settings //////////////////////////////////////////////
WIN_W, WIN_H = 72, 40
XOFF, YOFF = 27, 24

MAX_WIN_X = WIN_W - 1   # 71
MAX_WIN_Y = WIN_H - 1   # 39


# VISUALS ////////////////////////////////////////////////////////////////

def reset_screen():
    oled.fill(0)

def draw_line(x1, y1, x2, y2):
    if not (0 <= x1 < WIN_W and 0 <= y1 < WIN_H):
        return
    if not (0 <= x2 < WIN_W and 0 <= y2 < WIN_H):
        return

    oled.line(
        XOFF + x1,
        YOFF + y1,
        XOFF + x2,
        YOFF + y2,
        1
    )

def draw_in_window(text, x, y):
    oled.text(text, XOFF + x, YOFF + y)

def draw_ball(x, y):
    # bug-proof single pixel draw inside window
    if 0 <= x < WIN_W and 0 <= y < WIN_H:
        oled.pixel(XOFF + x, YOFF + y, 1)

# PHYSICAL //////////////////////////////////////////////////////////////

def pressed(pin):
    return pin.value() == 0

BTN_UP = machine.Pin(10, machine.Pin.IN, machine.Pin.PULL_UP)
BTN_DN = machine.Pin(8, machine.Pin.IN, machine.Pin.PULL_UP)

# GAME /////////////////////////////////////////////////////////////////

centerX = MAX_WIN_X // 2
centerY = MAX_WIN_Y // 2

def clamp(v, lo, hi):
    if v < lo:
        return lo
    if v > hi:
        return hi
    return v


while True:
    ypos = 0
    playerPos = 0

    move_down = True

    SEG = 10
    

    ballX = 0
    ballY = random.randint(1, MAX_WIN_Y-1)

    ballX_right = True
    ballY_up = False

    game_OVER = False

    while not game_OVER:
        reset_screen()

        # enemy //////////////////////////////////////////////////////////////////
        draw_line(MAX_WIN_X, ypos, MAX_WIN_X, ypos + SEG)

        if ballX > centerX:
            if ballY > ypos:
                ypos += 1
            elif ballY < ypos:
                ypos -= 1
        else:
            if ypos + SEG >= MAX_WIN_Y:
                move_down = False
            elif ypos <= 0:
                move_down = True

            if move_down:
                ypos += 1
            else:
                ypos -= 1

        # keep enemy paddle fully inside the window
        ypos = clamp(ypos, 0, MAX_WIN_Y - SEG)

        # PLAYER /////////////////////////////////////////////////////////////
        draw_line(1, playerPos, 1, playerPos + SEG)

        if pressed(BTN_DN) and playerPos > 0:
            playerPos -= 1      # move up (toward y=0)

        if pressed(BTN_UP) and playerPos < (MAX_WIN_Y - SEG):
            playerPos += 1      # move down (toward bottom)

        # BALL ////////////////////////////////////////////////////////////////////////////////////////////////
        draw_ball(ballX, ballY)

        # Y movement///////////////////////////////////////////////////////
        if ballY_up == True:
            ballY -= 1
        else:
            ballY += 1

        # bounce off top/bottom 
        if ballY >= MAX_WIN_Y:
            ballY = MAX_WIN_Y
            ballY_up = True
            print("hit bottom " + str(ballX) + ", " + str(ballY))

        if ballY <= 0:
            ballY = 0
            ballY_up = False
            print("hit top " + str(ballX) + ", " + str(ballY))

        # X movement/////////////////////////////////////////////////
        if ballX_right == True:
            ballX += 1
        else:
            ballX -= 1

        # bounce off right 
        if ballX >= MAX_WIN_X - 1:
            ballX = MAX_WIN_X - 1
            ballX_right = False
            print("hit right " + str(ballX) + ", " + str(ballY))

        if ballX <= 0:
            if (playerPos <= ballY) and (ballY <= playerPos + SEG):
                ballX = 0
                ballX_right = True
                print("hit left " + str(ballX) + ", " + str(ballY))
            else:
                game_OVER = True

        oled.show()

    if game_OVER == True:
        reset_screen()
        draw_in_window("GAME", 10, 15)
        draw_in_window("OVER", 10, 25)
        oled.show()
        time.sleep(2)

