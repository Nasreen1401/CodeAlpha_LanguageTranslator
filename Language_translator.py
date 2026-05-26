from tkinter import *
from tkinter import ttk, messagebox
from googletrans import Translator, LANGUAGES

translator = Translator()

def translate_text():
    text = input_text.get("1.0", END).strip()

    if text == "":
        messagebox.showwarning("Warning", "Please enter text")
        return

    src = source_lang.get()
    dest = target_lang.get()

    try:
        translated = translator.translate(text, src=src, dest=dest)

        output_text.delete("1.0", END)
        output_text.insert(END, translated.text)

    except Exception as e:
        messagebox.showerror("Error", str(e))

root = Tk()
root.title("Language Translation Tool")
root.geometry("600x500")

Label(root, text="Enter Text", font=("Arial", 14)).pack()

input_text = Text(root, height=8, width=60)
input_text.pack()

languages = list(LANGUAGES.keys())

frame = Frame(root)
frame.pack(pady=10)

source_lang = ttk.Combobox(frame, values=languages)
source_lang.set("en")
source_lang.grid(row=0, column=0, padx=10)

target_lang = ttk.Combobox(frame, values=languages)
target_lang.set("te")  # Telugu
target_lang.grid(row=0, column=1, padx=10)

Button(root, text="Translate", command=translate_text).pack(pady=10)

Label(root, text="Translated Text", font=("Arial", 14)).pack()

output_text = Text(root, height=8, width=60)
output_text.pack()

root.mainloop()
