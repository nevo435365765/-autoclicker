# autoclicker.py
import ctypes
import time
import threading

# הגדרות
CPS = 100  # קליקים לשנייה (ניתן לשנות)
CLICK_INTERVAL = 1.0 / CPS

# קודים ל‑mouse_event
MOUSEEVENTF_LEFTDOWN = 0x0002
MOUSEEVENTF_LEFTUP   = 0x0004

user32 = ctypes.windll.user32

running = False
exit_flag = False

def click_loop():
    global running, exit_flag
    while not exit_flag:
        if running:
            # שליחת לחיצה יחידה (down ואז up)
            user32.mouse_event(MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
            user32.mouse_event(MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
            # השהייה בין לחיצות
            time.sleep(CLICK_INTERVAL)
        else:
            time.sleep(0.01)

def key_watcher():
    # GetAsyncKeyState מחזירה ערך כשמקש לחוץ
    VK_F6 = 0x75  # F6 - הפעלה/עצירה
    VK_F8 = 0x77  # F8 - יציאה
    global running, exit_flag
    while not exit_flag:
        state_f6 = user32.GetAsyncKeyState(VK_F6)
        state_f8 = user32.GetAsyncKeyState(VK_F8)
        if state_f6 & 0x8000:
            running = not running
            # debounce קצר
            time.sleep(0.3)
        if state_f8 & 0x8000:
            exit_flag = True
        time.sleep(0.01)

def main():
    print("AutoClicker (Windows)")
    print("F6 = start/stop, F8 = exit")
    print(f"Target CPS = {CPS} (interval {CLICK_INTERVAL:.4f} s)")
    t1 = threading.Thread(target=click_loop, daemon=True)
    t2 = threading.Thread(target=key_watcher, daemon=True)
    t1.start()
    t2.start()
    try:
        while not exit_flag:
            time.sleep(0.1)
    except KeyboardInterrupt:
        pass
    print("Exiting...")

if __name__ == "__main__":
    main()
