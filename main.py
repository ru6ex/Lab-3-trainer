"""Клавиатурный тренажёр на Tkinter."""

import tkinter as tk
from tkinter import messagebox

import settings
from trainer import PHRASES, count_errors, next_phrase, result

records = settings.load_records()
phrase = PHRASES["Русский"][0]
remaining = 60
total = errors = 0
timer = None


def record_key():
    prefix = "en_" if language.get() == "Английский" else ""
    return prefix + str(duration.get())


def refresh(*args):
    # К завершённым фразам добавляем текущую строку.
    text = typed.get()
    mistakes = errors + count_errors(phrase, text)
    stats, speed = result(total + len(text), mistakes, duration.get() - remaining)
    best = records[record_key()]
    info.config(
        text=f"{language.get()}     Осталось: {remaining} с     Рекорд: {best} зн/мин"
    )
    sample.config(text=phrase)
    summary.config(text=stats)
    return speed


def reset():
    global remaining, total, errors, timer, phrase
    phrase = PHRASES[language.get()][0]
    if timer is not None:
        window.after_cancel(timer)
    timer = None
    remaining = duration.get()
    total = errors = 0
    typed.set("")
    entry.config(state="disabled")
    start_button.config(state="normal")
    hint.config(text="Выберите нужную раскладку и нажмите «Начать».")


def start():
    global phrase, timer
    reset()
    phrase = next_phrase(language.get())
    refresh()
    start_button.config(state="disabled")
    entry.config(state="normal")
    entry.focus_set()
    hint.config(text="Наберите фразу целиком и нажмите Enter.")
    timer = window.after(1000, tick)


def submit(event):
    global phrase, total, errors
    if timer is None:
        return
    text = typed.get()
    if len(text) != len(phrase):
        hint.config(text=f"Нужно знаков: {len(phrase)}. Введено: {len(text)}.")
        return
    total += len(text)
    errors += count_errors(phrase, text)
    phrase = next_phrase(language.get())
    typed.set("")
    hint.config(text="Наберите следующую фразу и нажмите Enter.")


def tick():
    global remaining, timer
    remaining -= 1
    speed = refresh()
    if remaining > 0:
        timer = window.after(1000, tick)
        return

    timer = None
    entry.config(state="disabled")
    start_button.config(state="normal")
    message = "Время вышло!"
    key = record_key()
    if speed > records[key]:
        records[key] = speed
        refresh()
        message += " Новый рекорд!"
        if not settings.save_records(records):
            message += " Не удалось записать рекорд в файл."
    hint.config(text=message)


def help_text():
    messagebox.showinfo(
        "Правила",
        "Повторяйте фразы с учётом регистра, пробелов и знаков препинания.\n"
        "Enter открывает следующую фразу. Исправлять ошибки можно до Enter.\n"
        "Когда время закончится, последняя строка тоже пойдёт в зачёт.\n"
        "Смена языка или длительности сбрасывает попытку.",
    )


window = tk.Tk()
window.title("Клавиатурный тренажёр")
window.geometry(settings.SIZES[1])
window.minsize(550, 330)
language = tk.StringVar(value="Русский")
duration = tk.IntVar(value=60)
typed = tk.StringVar()

menu = tk.Menu(window)
file_menu = tk.Menu(menu, tearoff=False)
file_menu.add_command(label="Новая попытка", command=start)
file_menu.add_command(label="Выход", command=window.destroy)
menu.add_cascade(label="Файл", menu=file_menu)

options = tk.Menu(menu, tearoff=False)
for name in PHRASES:
    options.add_radiobutton(label=name, variable=language, value=name, command=reset)
options.add_separator()
for seconds in settings.TIMES:
    options.add_radiobutton(
        label=f"{seconds} секунд", variable=duration, value=seconds, command=reset
    )
options.add_separator()
for size in settings.SIZES:
    options.add_command(label=size, command=lambda s=size: window.geometry(s))
menu.add_cascade(label="Настройки", menu=options)
menu.add_command(label="Справка", command=help_text)
window.config(menu=menu)

tk.Label(window, text="Клавиатурный тренажёр", font=("Arial", 16, "bold")).pack(pady=12)
info = tk.Label(window, font=("Arial", 12))
info.pack()
sample = tk.Label(window, font=("Arial", 15), bg="white", relief="sunken", pady=8)
sample.pack(fill="x", padx=25, pady=12)
entry = tk.Entry(window, textvariable=typed, font=("Arial", 15))
entry.pack(fill="x", padx=25)
entry.bind("<Return>", submit)
entry.bind("<<Paste>>", lambda event: "break")
typed.trace_add("write", refresh)

hint = tk.Label(window, wraplength=500)
hint.pack(pady=8)
summary = tk.Label(window, font=("Arial", 12))
summary.pack()
buttons = tk.Frame(window)
buttons.pack(pady=15)
start_button = tk.Button(buttons, text="Начать", width=14, command=start)
start_button.pack(side="left", padx=5)
tk.Button(buttons, text="Заново", width=14, command=start).pack(side="left")

reset()
if __name__ == "__main__":
    window.mainloop()
