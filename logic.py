
import tkinter as tk
import random
import pyautogui
import webbrowser
import subprocess   
import os

root = tk.Tk()
root.withdraw()

##Editing the link below (the uncommented one will change what gets opened. Uncommenting the top link and comenting the lower one will set the path to a preset youtube video)
##LINK = "https://www.youtube.com/watch?v=LKvQJbd2Fog"
LINK = "https://www.youtube.com"
current_window = None
target_x = 0
target_y = 0
WIDTH = 300
HEIGHT = 200
mouse_was_inside = False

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

def create_window():
    global target_x, target_y, WIDTH, HEIGHT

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
