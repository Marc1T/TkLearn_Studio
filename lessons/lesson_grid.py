# Leçon 4 : Le gestionnaire de géométrie grid()
# grid() place les widgets dans une grille de lignes et colonnes.

import tkinter as tk

# Titre explicatif
titre = tk.Label(
    root,
    text="Grille 3x3 de boutons",
    font=("Arial", 14, "bold")
)
titre.grid(row=0, column=0, columnspan=3, pady=10)

# Grille de boutons 3x3
# row= définit la ligne, column= définit la colonne
for i in range(3):
    for j in range(3):
        btn = tk.Button(
            root,
            text=f"({i},{j})",
            width=8,
            height=2
        )
        # padx et pady ajoutent de l'espace autour du widget
        btn.grid(row=i+1, column=j, padx=5, pady=5)

# Démonstration de columnspan
# columnspan= permet à un widget d'occuper plusieurs colonnes
label_span = tk.Label(
    root,
    text="Ce label occupe 3 colonnes (columnspan=3)",
    bg="#E3F2FD",
    relief="groove",
    padx=10,
    pady=5
)
label_span.grid(row=4, column=0, columnspan=3, pady=10, sticky="ew")

# Démonstration de sticky
# sticky= contrôle l'alignement : n, s, e, w ou combinaisons
label_sticky = tk.Label(
    root,
    text="sticky='w' = aligné à gauche",
    bg="#FFF3E0"
)
label_sticky.grid(row=5, column=0, columnspan=3, sticky="w", padx=10, pady=5)

label_sticky2 = tk.Label(
    root,
    text="sticky='e' = aligné à droite",
    bg="#FFF3E0"
)
label_sticky2.grid(row=6, column=0, columnspan=3, sticky="e", padx=10, pady=5)
