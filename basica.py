import pyautogui
import time

pyautogui.hotkey("win","r")
time.sleep(3)                
pyautogui.write("recent")
pyautogui.press("enter") 
time.sleep(1) 
pyautogui.hotkey("Ctrl","a")
pyautogui.press("del") 
pyautogui.press("enter")