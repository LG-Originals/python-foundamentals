
# ==========================================
# PASSWORD GENERATOR 2.1
# ==========================================

# 1. IMPORT
import tkinter as tk
from tkinter import messagebox
import string
import secrets


# 2. COLORI
BG = "#0f172a"
CARD = "#1e293b"
WHITE = "#f8fafc"
GRAY = "#94a3b8"
GREEN = "#10b981"
HOVER = "#34d399"
RED = "#ef4444"


# 3. FINESTRA
window = tk.Tk()
window.title("Password Generator")
window.geometry("500x425")
window.resizable(False, False)
window.configure(bg=BG)

speciali = tk.BooleanVar()
password_generata = ""


# 4. FUNZIONI

def genera_password():
    global password_generata

    try:
        lunghezza = int(text_input.get())
    except ValueError:
        messagebox.showerror("Errore", "Inserisci un numero valido!")
        return

    if lunghezza <= 0:
        messagebox.showerror("Errore", "La lunghezza deve essere maggiore di zero!")
        return

    caratteri = string.ascii_letters + string.digits

    if speciali.get():
        caratteri += string.punctuation

    password_generata = ""

    for i in range(lunghezza):
        password_generata += secrets.choice(caratteri)

    text_output.config(text=password_generata)


def copia_password():
    if password_generata == "":
        messagebox.showerror("Errore", "Genera prima una password!")
        return

    window.clipboard_clear()
    window.clipboard_append(password_generata)
    messagebox.showinfo("Copiato", "Password copiata!")


def hover(button, colore):
    button.bind("<Enter>", lambda event: button.config(bg=HOVER))
    button.bind("<Leave>", lambda event: button.config(bg=colore))


# 5. INTERFACCIA

welcome_label = tk.Label(
    window,
    text="PASSWORD GENERATOR",
    font=("Helvetica", 20, "bold"),
    fg=WHITE,
    bg=BG
)
welcome_label.pack(pady=(25, 20))

input_label = tk.Label(
    window,
    text="Lunghezza della password",
    font=("Helvetica", 11),
    fg=GRAY,
    bg=BG
)
input_label.pack(pady=5)

text_input = tk.Entry(
    window,
    font=("Helvetica", 14),
    bg=CARD,
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat",
    justify="center"
)
text_input.pack(fill="x", padx=40, ipady=8)

special_checkbox = tk.Checkbutton(
    window,
    text="Includi caratteri speciali",
    variable=speciali,
    font=("Helvetica", 10),
    fg=GRAY,
    bg=BG,
    activebackground=BG,
    activeforeground=WHITE,
    selectcolor=CARD
)
special_checkbox.pack(pady=12)

first_button = tk.Button(
    window,
    text="GENERA PASSWORD",
    command=genera_password,
    bg=GREEN,
    fg=BG,
    font=("Helvetica", 11, "bold"),
    relief="flat",
    cursor="hand2"
)
first_button.pack(fill="x", padx=40, ipady=9)
hover(first_button, GREEN)

text_output = tk.Label(
    window,
    text="La password apparirà qui",
    font=("Helvetica", 13, "bold"),
    fg=WHITE,
    bg=CARD,
    wraplength=420
)
text_output.pack(fill="x", padx=40, pady=20, ipady=15)

copy_button = tk.Button(
    window,
    text="COPIA PASSWORD",
    command=copia_password,
    bg=CARD,
    fg=WHITE,
    font=("Helvetica", 10, "bold"),
    relief="flat",
    cursor="hand2"
)
copy_button.pack(fill="x", padx=40, ipady=8)
hover(copy_button, CARD)


# 6. AVVIO
if __name__ == "__main__":
    window.mainloop()
