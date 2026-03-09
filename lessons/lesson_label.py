# Leçon 1 : Le widget Label
# Un Label affiche du texte ou une image statique.

import tkinter as tk

# Label simple avec texte
label1 = tk.Label(root, text="Bienvenue dans TkLearn Studio !")
label1.pack(pady=10)

# Label avec couleurs personnalisées (fg=texte, bg=fond)
label2 = tk.Label(
    root,
    text="Label avec couleurs",
    fg="#FFFFFF",
    bg="#0078D4"
)
label2.pack(pady=10)

# Label avec police personnalisée (family, size, weight)
label3 = tk.Label(
    root,
    text="Police personnalisée",
    font=("Arial", 16, "bold")
)
label3.pack(pady=10)

# Label avec relief visible (raised, sunken, ridge, groove, flat)
label4 = tk.Label(
    root,
    text="Label avec relief",
    relief="ridge",
    borderwidth=3,
    padx=20,
    pady=10
)
label4.pack(pady=10)
