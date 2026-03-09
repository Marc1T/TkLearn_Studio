# Leçon 2 : Le widget Button et les événements
# Un Button déclenche une action via l'option command=

import tkinter as tk

# Variable pour stocker le compteur
compteur = 0

# Fonction callback - appelée quand on clique sur le bouton
# Le principe : command= prend une REFERENCE de fonction (sans parenthèses)
def incrementer():
    global compteur
    compteur += 1
    label_resultat.config(text=f"Compteur : {compteur}")

# Label pour afficher le résultat
label_resultat = tk.Label(
    root,
    text="Compteur : 0",
    font=("Arial", 14)
)
label_resultat.pack(pady=20)

# Bouton avec command= pointant vers la fonction
# IMPORTANT : on écrit command=incrementer et NON command=incrementer()
btn_incrementer = tk.Button(
    root,
    text="Cliquez-moi !",
    command=incrementer,
    font=("Arial", 12),
    bg="#28A745",
    fg="#FFFFFF",
    padx=20,
    pady=10
)
btn_incrementer.pack(pady=10)

# Bouton de remise à zéro
def reinitialiser():
    global compteur
    compteur = 0
    label_resultat.config(text="Compteur : 0")

btn_reset = tk.Button(
    root,
    text="Réinitialiser",
    command=reinitialiser,
    font=("Arial", 10)
)
btn_reset.pack(pady=5)
