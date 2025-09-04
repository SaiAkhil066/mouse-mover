import pyautogui
import time
import random
import sys
from datetime import datetime

# Disable pyautogui failsafe (moving mouse to corner won't stop the script)
pyautogui.FAILSAFE = False

def keep_active():
    print("Mouse Mover Started - Press Ctrl+C to stop")
    print("The mouse will move slightly every few seconds to keep the system active")
    print("-" * 50)
    
    move_count = 0
    
    try:
        while True:
            # Get current mouse position
            current_x, current_y = pyautogui.position()
            
            # Generate small random movement (1-3 pixels)
            move_x = random.randint(-2, 2)
            move_y = random.randint(-2, 2)
            
            # Move mouse slightly
            pyautogui.moveTo(current_x + move_x, current_y + move_y, duration=0.1)
            
            # Move back to original position (makes movement less noticeable)
            pyautogui.moveTo(current_x, current_y, duration=0.1)
            
            move_count += 1
            
            # Print status every 10 movements
            if move_count % 10 == 0:
                print(f"[{datetime.now().strftime('%H:%M:%S')}] Active - Movements: {move_count}")
            
            # Wait 2-4 seconds before next movement (randomized to seem more natural)
            wait_time = random.uniform(2, 4)
            time.sleep(wait_time)
            
    except KeyboardInterrupt:
        print(f"\nMouse Mover Stopped - Total movements: {move_count}")
        sys.exit(0)

if __name__ == "__main__":
    keep_active()