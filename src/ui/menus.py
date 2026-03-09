"""
Barre de menus de l'application.
Module View pur : construit les menus et appelle les callbacks du Controller.
"""

import tkinter as tk
from tkinter import colorchooser, messagebox
import webbrowser

from src.utils.constants import APP_TITLE, APP_VERSION


class MenuBar(tk.Menu):
    """
    Barre de menus principale. Ne contient aucune logique métier.
    Tous les callbacks sont fournis par le Controller.
    """

    def __init__(self, parent, callbacks: dict):
        """
        Initialise la barre de menus.
        
        Args:
            parent: Fenêtre principale
            callbacks: Dictionnaire des callbacks fournis par le Controller
        """
        super().__init__(parent)
        
        self._callbacks = callbacks
        self._parent = parent
        
        self._build_file_menu()
    
    def _get_callback(self, name: str):
        """Récupère un callback de manière sûre."""
        callback = self._callbacks.get(name)
        if callback:
            return callback
        return lambda: None  # Fallback silencieux
        self._build_lessons_menu()
        self._build_run_menu()
        self._build_tools_menu()
        self._build_ai_menu()
        self._build_help_menu()

    def _build_file_menu(self):
        """Construit le menu Fichier."""
        menu = tk.Menu(self, tearoff=0)
        
        menu.add_command(
            label="Nouveau",
            accelerator="Ctrl+N",
            command=self._get_callback("new_file")
        )
        menu.add_command(
            label="Ouvrir",
            accelerator="Ctrl+O",
            command=self._get_callback("open_file")
        )
        menu.add_command(
            label="Enregistrer",
            accelerator="Ctrl+S",
            command=self._get_callback("save_file")
        )
        menu.add_command(
            label="Enregistrer sous...",
            command=self._get_callback("save_as")
        )
        menu.add_separator()
        menu.add_command(
            label="Quitter",
            accelerator="Ctrl+Q",
            command=self._get_callback("quit")
        )
        
        self.add_cascade(label="Fichier", menu=menu)

    def _build_lessons_menu(self):
        """Construit le menu Leçons."""
        menu = tk.Menu(self, tearoff=0)
        
        menu.add_command(
            label="01 - Label",
            command=lambda: self._load_lesson("lesson_label")
        )
        menu.add_command(
            label="02 - Bouton et Événements",
            command=lambda: self._load_lesson("lesson_button")
        )
        menu.add_command(
            label="03 - Entry et Formulaire",
            command=lambda: self._load_lesson("lesson_entry")
        )
        menu.add_command(
            label="04 - Placement Grid",
            command=lambda: self._load_lesson("lesson_grid")
        )
        
        self.add_cascade(label="Leçons", menu=menu)

    def _load_lesson(self, lesson_id: str):
        """Délègue le chargement de leçon au callback Controller."""
        callback = self._callbacks.get("load_lesson")
        if callback:
            callback(lesson_id)

    def _build_run_menu(self):
        """Construit le menu Exécution."""
        menu = tk.Menu(self, tearoff=0)
        
        menu.add_command(
            label="Lancer",
            accelerator="F5",
            command=self._get_callback("run_code")
        )
        menu.add_command(
            label="Réinitialiser l'aperçu",
            command=self._get_callback("reset_preview")
        )
        
        self.add_cascade(label="Exécution", menu=menu)

    def _build_tools_menu(self):
        """Construit le menu Outils."""
        menu = tk.Menu(self, tearoff=0)
        
        menu.add_command(
            label="Sélecteur de couleurs",
            command=self._open_color_picker
        )
        menu.add_command(
            label="Aide-mémoire Widgets",
            command=self._show_widget_cheatsheet
        )
        
        self.add_cascade(label="Outils", menu=menu)

    def _open_color_picker(self):
        """Ouvre le sélecteur de couleurs et transmet la valeur au Controller."""
        color = colorchooser.askcolor(title="Sélectionner une couleur")
        if color[1]:  # color[1] est le code hex
            callback = self._callbacks.get("insert_color")
            if callback:
                callback(color[1])

    def _show_widget_cheatsheet(self):
        """Affiche l'aide-mémoire des widgets Tkinter."""
        cheatsheet = tk.Toplevel(self._parent)
        cheatsheet.title("Aide-mémoire Widgets Tkinter")
        cheatsheet.geometry("600x450")
        cheatsheet.resizable(False, False)
        
        # Contenu du tableau
        content = """
╔══════════════════╦═══════════════════════════════════════════════════╗
║ WIDGET           ║ OPTIONS PRINCIPALES                               ║
╠══════════════════╬═══════════════════════════════════════════════════╣
║ Label            ║ text, font, fg, bg, relief, anchor, wraplength    ║
║ Button           ║ text, command, state, width, height               ║
║ Entry            ║ textvariable, show, width, state                  ║
║ Text             ║ width, height, wrap, state, font                  ║
║ Frame            ║ bg, relief, borderwidth, padx, pady               ║
║ Canvas           ║ width, height, bg, scrollregion                   ║
║ Listbox          ║ selectmode, height, listvariable                  ║
║ Checkbutton      ║ text, variable, onvalue, offvalue, command        ║
║ Radiobutton      ║ text, variable, value, command                    ║
║ Scale            ║ from_, to, orient, command, variable              ║
║ Spinbox          ║ from_, to, values, textvariable                   ║
║ Combobox (ttk)   ║ values, textvariable, state                       ║
╠══════════════════╬═══════════════════════════════════════════════════╣
║ GRID OPTIONS     ║ row, column, rowspan, columnspan, sticky, padx    ║
║ PACK OPTIONS     ║ side, fill, expand, padx, pady, anchor            ║
╚══════════════════╩═══════════════════════════════════════════════════╝
        """
        
        text_widget = tk.Text(
            cheatsheet,
            font=("Consolas", 10),
            wrap=tk.NONE,
            padx=10,
            pady=10
        )
        text_widget.pack(fill=tk.BOTH, expand=True)
        text_widget.insert("1.0", content.strip())
        text_widget.configure(state=tk.DISABLED)

    def _build_ai_menu(self):
        """Construit le menu Assistant IA."""
        menu = tk.Menu(self, tearoff=0)
        
        menu.add_command(
            label="Corriger le code",
            accelerator="Ctrl+E",
            command=self._get_callback("ai_fix_code")
        )
        menu.add_command(
            label="Générer du code",
            accelerator="Ctrl+G",
            command=self._get_callback("ai_generate_code")
        )
        
        self.add_cascade(label="Assistant IA", menu=menu)

    def _build_help_menu(self):
        """Construit le menu Aide."""
        menu = tk.Menu(self, tearoff=0)
        
        menu.add_command(
            label="Documentation Tkinter",
            command=self._open_tkinter_docs
        )
        menu.add_command(
            label="À propos",
            command=self._show_about
        )
        
        self.add_cascade(label="Aide", menu=menu)

    def _open_tkinter_docs(self):
        """Ouvre la documentation officielle Tkinter dans le navigateur."""
        webbrowser.open("https://docs.python.org/3/library/tkinter.html")

    def _show_about(self):
        """Affiche la boîte de dialogue À propos."""
        messagebox.showinfo(
            "À propos",
            f"{APP_TITLE} v{APP_VERSION}\n\n"
            "Un bac à sable pédagogique pour apprendre Tkinter.\n\n"
            "Écrivez du code Python/Tkinter et visualisez\n"
            "le résultat instantanément."
        )
