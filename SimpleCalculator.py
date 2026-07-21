#This is a calculator project made by mxtopleZZZ
import math
import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.configure(bg="#e3e3e3")

output = tk.Label(root, text="", font="Arimo 30", anchor="e",  bg="#e3e3e3")
output.pack(pady=10)

btn_frame = tk.Frame(root, bg="#e3e3e3", width=290, height=325)
btn_frame.pack()

def make_button(text, command):
    button = tk.Button(btn_frame, text=text, command=command, font="Arimo 20", width=5, height=2, bg="#f1f1f1", relief="flat", activebackground="#d1d1d1")
    return button

def calculate():
    try:
        result = eval(output.cget("text"))
        output.config(text=str(result))
    except Exception as e:
        output.config(text="Error")

if __name__ == "__main__":
    buttons = [
        ("(", lambda: output.config(text=output.cget("text") + "(")),
        (")", lambda: output.config(text=output.cget("text") + ")")),
        ("%", lambda: output.config(text=output.cget("text") + "%")),
        ("⌫", lambda: output.config(text=output.cget("text")[:-1])),
        ("7", lambda: output.config(text=output.cget("text") + "7")),
        ("8", lambda: output.config(text=output.cget("text") + "8")),
        ("9", lambda: output.config(text=output.cget("text") + "9")),
        ("÷", lambda: output.config(text=output.cget("text") + "/")),
        ("4", lambda: output.config(text=output.cget("text") + "4")),
        ("5", lambda: output.config(text=output.cget("text") + "5")),
        ("6", lambda: output.config(text=output.cget("text") + "6")),
        ("×", lambda: output.config(text=output.cget("text") + "*")),
        ("1", lambda: output.config(text=output.cget("text") + "1")),
        ("2", lambda: output.config(text=output.cget("text") + "2")),
        ("3", lambda: output.config(text=output.cget("text") + "3")),
        ("+", lambda: output.config(text=output.cget("text") + "+")),
        ("0", lambda: output.config(text=output.cget("text") + "0")),
        (".", lambda: output.config(text=output.cget("text") + ".")),
        ("=", calculate),
        ("C", lambda: output.config(text="")),
    ]

    for i, (text, command) in enumerate(buttons):
        button = make_button(text, command)
        button.grid(row=i // 4, column=i % 4, sticky="nsew", padx=2, pady=2)

    for i in range(4):
        btn_frame.columnconfigure(i, weight=1)
    for i in range(4):
        btn_frame.rowconfigure(i, weight=1)



root.columnconfigure(0, weight=1)

root.mainloop()