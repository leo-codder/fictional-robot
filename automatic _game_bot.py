import pyautogui
import time
import keyboard
import webbrowser

pyautogui.PAUSE = 0
webbrowser.open("https://humanbenchmark.com/tests/aim")
time.sleep(3)

while not keyboard.is_pressed("delete"):
    try:
        location_of_strike = pyautogui.locateCenterOnScreen("target.png", confidence=0.5, grayscale=True)
        pyautogui.click(location_of_strike)
    except pyautogui.ImageNotFoundException:
        pass

    try:
        pyautogui.locateCenterOnScreen("end.png", confidence=0.6, grayscale=True)
        print("Completed task.")
        break
    except pyautogui.ImageNotFoundException:
        pass