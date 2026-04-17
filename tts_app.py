import tkinter as tk
from tkinter import filedialog, messagebox
from gtts import gTTS
import os
from playsound import playsound

# глобальний файл
AUDIO_FILE = "output.mp3"


def generate_speech():

    text = text_box.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning("Warning", "Enter text first")
        return

    lang = language_var.get()

    try:
        tts = gTTS(text=text, lang=lang)
        tts.save(AUDIO_FILE)

        status_label.config(text="Audio generated successfully")

    except Exception as e:
        messagebox.showerror("Error", str(e))


def play_audio():

    if not os.path.exists(AUDIO_FILE):
        messagebox.showwarning("Warning", "Generate audio first")
        return

    try:
        playsound(AUDIO_FILE)
    except:
        messagebox.showerror("Error", "Cannot play audio")


def save_audio():

    if not os.path.exists(AUDIO_FILE):
        messagebox.showwarning("Warning", "Generate audio first")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".mp3",
        filetypes=[("MP3 files", "*.mp3")]
    )

    if file_path:
        os.rename(AUDIO_FILE, file_path)
        status_label.config(text="File saved")


def clear_text():
    text_box.delete("1.0", tk.END)
    status_label.config(text="Cleared")


# ===== GUI =====

window = tk.Tk()
window.title("Text-to-Speech App")
window.geometry("600x500")
window.configure(bg="#f0f0f0")

# заголовок
title = tk.Label(
    window,
    text="Text to Speech Converter",
    font=("Arial", 18, "bold"),
    bg="#f0f0f0"
)
title.pack(pady=10)

# текстове поле
text_box = tk.Text(
    window,
    height=10,
    width=60,
    font=("Arial", 12)
)
text_box.pack(pady=10)

# вибір мови
frame_lang = tk.Frame(window, bg="#f0f0f0")
frame_lang.pack(pady=5)

tk.Label(frame_lang, text="Language:", bg="#f0f0f0").pack(side=tk.LEFT)

language_var = tk.StringVar(value="en")

lang_menu = tk.OptionMenu(
    frame_lang,
    language_var,
    "en", "uk"
)
lang_menu.pack(side=tk.LEFT)

# кнопки
frame_buttons = tk.Frame(window, bg="#f0f0f0")
frame_buttons.pack(pady=10)

btn_generate = tk.Button(
    frame_buttons,
    text="Generate",
    command=generate_speech,
    width=12,
    bg="#4CAF50",
    fg="white"
)
btn_generate.grid(row=0, column=0, padx=5)

btn_play = tk.Button(
    frame_buttons,
    text="Play",
    command=play_audio,
    width=12
)
btn_play.grid(row=0, column=1, padx=5)

btn_save = tk.Button(
    frame_buttons,
    text="Save",
    command=save_audio,
    width=12
)
btn_save.grid(row=0, column=2, padx=5)

btn_clear = tk.Button(
    frame_buttons,
    text="Clear",
    command=clear_text,
    width=12
)
btn_clear.grid(row=0, column=3, padx=5)

# статус
status_label = tk.Label(
    window,
    text="Ready",
    bg="#f0f0f0",
    fg="blue"
)
status_label.pack(pady=10)

window.mainloop()