
import tkinter as tk
import random
import pyautogui
import webbrowser
import subprocess   
import os

root = tk.Tk()
root.withdraw()


##LINK = "https://www.youtube.com/watch?v=LKvQJbd2Fog"
LINK = "https://www.youtube.com"
LINK_DECOY = "https://www.youtube.com/watch?v=dQw4w9WgXcQ&list=RDdQw4w9WgXcQ&start_radio=1"

current_window = None
decoy_win = None

target_x = 0
target_y = 0
WIDTH = 300
HEIGHT = 200
mouse_was_inside = False

decoy_rand = 17

def open_link():
    firefox_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

    if os.path.exists(firefox_path):
        subprocess.Popen([
            firefox_path,
            "--incognito",
            LINK
        ])
    else:
        print("Firefox was not found at:", firefox_path)
    root.destroy()

def open_decoy():
    global decoy_win

    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

    if os.path.exists(chrome_path):
        subprocess.Popen([
            chrome_path,
            "--incognito",
            LINK_DECOY
        ])
    else:
        print("Chrome was not found at:", chrome_path)

    if decoy_win is not None:
        decoy_win.destroy()
        decoy_win = None

def create_window():
    global target_x, target_y, WIDTH, HEIGHT, decoy_win

    if random.randint(1, 25) == decoy_rand:
        decoy_win = decoy_window()

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    target_x = random.randint(0, screen_width - WIDTH)
    target_y = random.randint(0, screen_height - HEIGHT)

    new_window = tk.Toplevel(root)
    new_window.title("Random Window")
    new_window.geometry(
        f"{WIDTH}x{HEIGHT}+{target_x}+{target_y}"
    )

    button = tk.Button(
        new_window,
        text="Start",
        command=open_link,
        bg="blue",
        fg="white",
        font=("Times New Roman", 16),
        width=12,
        height=2
    )
    button.pack(pady=50)

    return new_window

def decoy_window():
    global target_x, target_y, WIDTH, HEIGHT
    
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    target_x = random.randint(0, screen_width - WIDTH)
    target_y = random.randint(0, screen_height - HEIGHT)

    new_window = tk.Toplevel(root)
    new_window.title("Decoy Window")
    new_window.geometry(
        f"{WIDTH}x{HEIGHT}+{target_x}+{target_y}"
    )

    button_decoy = tk.Button(
        new_window,
        text="Start",
        command=open_decoy,
        bg="blue",
        fg="white",
        font=("Times New Roman", 16),
        width=12,
        height=2
    )
    button_decoy.pack(pady=50)

    return new_window

def teleport_window():
    global current_window, mouse_was_inside 

    if current_window is not None:
        current_window.destroy()

    mouse_was_inside = False
    current_window = create_window()


def check_mouse():
    global mouse_was_inside

    mouse_x, mouse_y = pyautogui.position()

    inside = (
        target_x <= mouse_x <= target_x + WIDTH
        and target_y <= mouse_y <= target_y + HEIGHT
    )

    if inside and not mouse_was_inside:
        teleport_window()

    mouse_was_inside = inside

    root.after(10, check_mouse)


current_window = create_window()

root.bind_all("<Escape>", lambda event: root.destroy())

check_mouse()
root.mainloop()
