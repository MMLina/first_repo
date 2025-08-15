import datetime
import time
import random
import pyautogui

pyautogui.FAILSAFE = False
debug = False
LOOP_MAX = 100000
sleepSec = 60
movePix = 100


def loop():
    loop = 0
    latestX, latestY = pyautogui.position()
    while loop < LOOP_MAX:
        try:
            screenW, screenH = pyautogui.size()
            #time.sleep(sleepSec)
            currentX, currentY = pyautogui.position()
            if abs(currentX - latestX) < 10 and abs(currentY - latestY) < 10:
                pyautogui.move(movePix * 2, movePix * 2, duration=0.5, tween=pyautogui.easeInOutQuad)
                x = currentX + movePix
                y = currentY + movePix
                if x > (screenH - 100):
                    x = int(screenW / 3)
                if y > (screenW - 100):
                    y = int(screenH / 2)
                pyautogui.moveTo(x, y, duration=0.5, tween=pyautogui.easeInOutQuad)
                pyautogui.press('shift')
                msg = "loop data {} - {}  {} ms".format(random.randint(1000000, 9999999), x, y)
                log(msg)
            else:
                if debug:
                    log("keep..")
            latestX, latestY = pyautogui.position()
            loop = loop + 1
            time.sleep(sleepSec)
        except Exception as e:
            print(str(e))


def log(msg):
    print(msg)


if __name__ == '__main__':
    loop()
