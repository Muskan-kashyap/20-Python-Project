import time
import pyautogui

def take_screenshot():
    name = int(round(time.time() * 1000))
    name = 'screenshot_{}.png'.format(name)

    time.sleep(3)
        
    screenshot = pyautogui.screenshot()
    
    screenshot.save(name)
    screenshot.show()
    
    print("Screenshot taken")    

take_screenshot()
