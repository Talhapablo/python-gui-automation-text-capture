import pyautogui
import pyperclip
import time

# Small delay so you can switch to the target window
time.sleep(3)

# 1. Click on the icon
pyautogui.click(1385, 1039)
time.sleep(0.5)

# 2. Drag to select text
pyautogui.moveTo(714, 154)
pyautogui.dragTo(1839, 904, duration=0.8, button='left')
time.sleep(0.5)

# 3. Copy selected text (Ctrl + C)
pyautogui.hotkey('ctrl', 'c')
time.sleep(0.5)

# 4. Get text from clipboard
copied_text = pyperclip.paste()

# 5. Print or use the variable
print("Copied Text:")
print(copied_text)
