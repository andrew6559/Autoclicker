import tkinter as tk
from pynput import keyboard as KB
from pynput.mouse import Button, Controller

root = tk.Tk()
rest = tk.IntVar(value=10)
root.attributes("-topmost", True)
root.title("Autoclicker")
root.geometry("300x300")

tk.Label(root, text="Autoclicker",font=("Arial", 18, "bold")).pack(pady=10)

status_label = tk.Label(
    root,
    text="STOPPED",
    font=("Arial", 14, "bold"),
)
status_label.pack(pady=5)
tk.Label(root, text="Rest Time in Milliseconds.",font=("Arial", 10, "bold")).pack()


def only_numbers(new_value):
    return new_value == "" or new_value.isdigit()
vcmd = (root.register(only_numbers), "%P")
timeinput = tk.Entry(
    root,
    font=("Arial", 14, "bold"),
    textvariable=rest,
    justify="center",
    validate="key",
    validatecommand=vcmd
)
timeinput.pack()

tk.Label(root, text="Toggle Which Mouse Button You Want to Use.",font=("Arial", 10, "bold")).pack(pady=5)

selection = tk.Button(
    root,
    text= "Right Mouse Button",
    font=("Arial", 10, "bold"),
    width= 35
)
selection.pack()

Hotkey = "*"
HotkeyActive = False
key_held = False  # Prevents key-repeat double triggers
mouse = Controller()
listener = None

def on_press(key):
    global HotkeyActive, key_held
    try:
        if key.char == Hotkey and not key_held:
            key_held = True
            HotkeyActive = not HotkeyActive
    except AttributeError:
        pass

def on_release(key):
    global key_held
    try:
        if key.char == Hotkey:
            key_held = False
    except AttributeError:
        pass

def loop():
    if HotkeyActive:
        status_label.config(text="RUNNING")
        mouse.click(Button.left)
        root.after(rest.get(), loop)
        
    else:
        status_label.config(text="STOPPED")
        root.after(50, loop)

def start_services():
    global listener
    if listener is None:  # Guarantees only ONE listener can ever start
        listener = KB.Listener(on_press=on_press, on_release=on_release)
        listener.start()
    loop()

def on_close():
    if listener is not None:
        listener.stop()
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_close)
root.after(100, start_services)
root.mainloop()
