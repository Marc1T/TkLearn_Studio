# 🎓 TkLearn Studio

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green.svg)](https://docs.python.org/3/library/tkinter.html)
[![Mistral AI](https://img.shields.io/badge/AI-Mistral-orange.svg)](https://mistral.ai/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**TkLearn Studio** est un IDE pédagogique conçu pour apprendre la création d'interfaces graphiques avec Python et Tkinter. Il offre un environnement interactif avec prévisualisation en temps réel et assistance IA.

![TkLearn Studio Screenshot](assets/interface_overview.png)

---

## Fonctionnalités

### Éditeur de Code

- Coloration syntaxique Python (mots-clés, chaînes, commentaires, nombres)
- Thème sombre style VS Code
- Support Undo/Redo (50 actions)
- Défilement horizontal et vertical

### Aperçu en Temps Réel

- Exécution instantanée du code Tkinter
- Variable `root` automatiquement disponible
- Pas besoin de `tk.Tk()` ni `mainloop()`

### Console Intégrée

- Messages colorés (succès, erreur, avertissement, info)
- Horodatage automatique
- Limite de 500 lignes

### Leçons Interactives

- **Label** : Affichage de texte
- **Button** : Boutons et événements
- **Entry** : Champs de saisie
- **Grid** : Disposition en grille

### Assistant IA (Mistral)

- Correction automatique du code
- Génération de code à partir de descriptions en langage naturel
- Explications détaillées des corrections

---

## Installation

### Prérequis

- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)

### Étapes

1. **Cloner le dépôt**

```bash
git clone https://github.com/votre-utilisateur/tklearn-studio.git
cd tklearn-studio
```

2. **Installer les dépendances**

```bash
pip install -r requirements.txt
```

3. **Configurer l'IA (optionnel)**

Créez un fichier `.env` à la racine :

```env
MISTRAL_API_KEY=votre_cle_api_mistral
```

4. **Lancer l'application**

```bash
python main.py
```

---

## Raccourcis Clavier

| Raccourci        | Action            |
| ---------------- | ----------------- |
| `F5`           | Exécuter le code |
| `Ctrl+N`       | Nouveau fichier   |
| `Ctrl+O`       | Ouvrir un fichier |
| `Ctrl+S`       | Enregistrer       |
| `Ctrl+Shift+S` | Enregistrer sous  |

---

## Structure du Projet

```
tklearn_studio/
├── main.py                 # Contrôleur principal (MVC)
├── requirements.txt        # Dépendances Python
├── .env                    # Clé API Mistral (à créer)
├── README.md
│
├── assets/
│   └── icons/              # Icônes de l'interface
│
├── lessons/                # Leçons Tkinter
│   ├── lesson_label.py
│   ├── lesson_button.py
│   ├── lesson_entry.py
│   └── lesson_grid.py
│
└── src/
    ├── core/               # Logique métier (Model)
    │   ├── ai_client.py    # Client API Mistral
    │   ├── executor.py     # Exécution sécurisée du code
    │   ├── file_manager.py # Gestion des fichiers
    │   └── lesson_loader.py
    │
    ├── ui/                 # Interface graphique (View)
    │   ├── ai_panel.py     # Fenêtre assistant IA
    │   ├── console.py      # Zone console
    │   ├── editor.py       # Éditeur de code
    │   ├── menus.py        # Barre de menus
    │   └── preview.py      # Zone d'aperçu
    │
    └── utils/              # Utilitaires
        ├── constants.py    # Constantes globales
        └── helpers.py      # Fonctions utilitaires
```

---

## Architecture MVC

TkLearn Studio suit le patron **Modèle-Vue-Contrôleur** :

- **Model** (`src/core/`) : Logique métier sans dépendance à l'interface
- **View** (`src/ui/`) : Composants d'affichage Tkinter purs
- **Controller** (`main.py`) : Coordination et flux de données

---

## Configuration

### Constantes principales (`src/utils/constants.py`)

```python
APP_TITLE = "TkLearn Studio"
APP_VERSION = "1.0.0"
WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 850

# Couleurs
COLOR_ACCENT = "#0078D4"      # Bleu principal
COLOR_SUCCESS = "#28A745"     # Vert succès
COLOR_ERROR = "#DC3545"       # Rouge erreur
```

---

## Exemple d'utilisation

```python
# Ce code s'exécute dans TkLearn Studio
# La variable 'root' est automatiquement disponible

import tkinter as tk

label = tk.Label(
    root,
    text="Bonjour TkLearn Studio !",
    font=("Segoe UI", 16, "bold"),
    fg="#0078D4"
)
label.pack(pady=20)

def on_click():
    label.config(text="Bravo ! 🎉")

bouton = tk.Button(
    root,
    text="Cliquez-moi",
    command=on_click,
    bg="#28A745",
    fg="white"
)
bouton.pack()
```

---

## Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :

1. Fork le projet
2. Créer une branche (`git checkout -b feature/nouvelle-fonctionnalite`)
3. Commit vos changements (`git commit -m 'Ajout d'une fonctionnalité'`)
4. Push sur la branche (`git push origin feature/nouvelle-fonctionnalite`)
5. Ouvrir une Pull Request

---

## Licence

Ce projet est sous licence MIT. Voir le fichier [LICENSE](LICENSE) pour plus de détails.

---

## Auteur

**NANKOULI Marc Thierry** - Projet TP 03 - 4AS2

---

## Remerciements

- [Python](https://www.python.org/) pour le langage
- [Tkinter](https://docs.python.org/3/library/tkinter.html) pour la bibliothèque GUI
- [Mistral AI](https://mistral.ai/) pour l'API d'intelligence artificielle
