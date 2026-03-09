# Leçon 3 : Le widget Entry et les formulaires
# Un Entry permet la saisie de texte sur une ligne.

import tkinter as tk

# Création d'un formulaire avec grid()
# Les Labels servent d'étiquettes pour les champs

# Ligne 0 : Champ Nom
label_nom = tk.Label(root, text="Nom :", font=("Arial", 11))
label_nom.grid(row=0, column=0, padx=10, pady=10, sticky="e")

entry_nom = tk.Entry(root, width=30, font=("Arial", 11))
entry_nom.grid(row=0, column=1, padx=10, pady=10)

# Ligne 1 : Champ Email
label_email = tk.Label(root, text="Email :", font=("Arial", 11))
label_email.grid(row=1, column=0, padx=10, pady=10, sticky="e")

entry_email = tk.Entry(root, width=30, font=("Arial", 11))
entry_email.grid(row=1, column=1, padx=10, pady=10)

# Ligne 2 : Label pour afficher le résultat
label_resultat = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    fg="#0078D4"
)
label_resultat.grid(row=2, column=0, columnspan=2, pady=10)

# Fonction de validation
# .get() récupère le contenu actuel d'un Entry
def valider():
    nom = entry_nom.get()
    email = entry_email.get()
    
    if nom and email:
        label_resultat.config(text=f"Bonjour {nom} ! Email : {email}")
    else:
        label_resultat.config(text="Veuillez remplir tous les champs.")

# Ligne 3 : Bouton Valider
btn_valider = tk.Button(
    root,
    text="Valider",
    command=valider,
    font=("Arial", 11),
    bg="#0078D4",
    fg="#FFFFFF",
    padx=20
)
btn_valider.grid(row=3, column=0, columnspan=2, pady=20)
