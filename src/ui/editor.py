"""
Zone d'édition de code Python avec coloration syntaxique.
Module View pur : uniquement de l'affichage Tkinter.
"""

import re
import tkinter as tk
from tkinter import ttk

from src.utils.constants import (
    COLOR_BG_EDITOR,
    COLOR_FG_EDITOR,
    FONT_MONO,
    SYNTAX,
    KEYWORDS,
    BUILTINS,
)
from src.utils.helpers import load_icon


class EditorZone(ttk.Frame):
    """
    Zone d'édition de code Python avec coloration syntaxique par tags.
    """

    def __init__(self, parent):
        """
        Initialise l'éditeur.
        
        Args:
            parent: Widget parent
        """
        super().__init__(parent)
        
        self._setup_ui()
        self._configure_tags()
        self._bind_events()

    def _setup_ui(self):
        """Configure le layout interne de l'éditeur."""
        # En-tête avec icône et label
        header = ttk.Frame(self)
        header.pack(fill=tk.X, pady=(0, 4))

        # Tentative de chargement de l'icône
        self._icon = load_icon("code.png")
        if self._icon:
            icon_label = ttk.Label(header, image=self._icon)
            icon_label.pack(side=tk.LEFT, padx=(8, 2))

        # Titre avec emoji si pas d'icône
        title_text = "📝 Éditeur de Code" if not self._icon else "Éditeur de Code"
        self._title_label = ttk.Label(
            header, text=title_text, style="EditorHeader.TLabel"
        )
        self._title_label.pack(side=tk.LEFT, padx=5)
        
        # Ligne de séparation subtile
        separator = ttk.Separator(self, orient=tk.HORIZONTAL)
        separator.pack(fill=tk.X, pady=(0, 2))

        # Corps : Text + Scrollbars en grid
        body = ttk.Frame(self)
        body.pack(fill=tk.BOTH, expand=True)
        body.columnconfigure(0, weight=1)
        body.rowconfigure(0, weight=1)

        # Widget Text principal
        self._text = tk.Text(
            body,
            bg=COLOR_BG_EDITOR,
            fg=COLOR_FG_EDITOR,
            font=FONT_MONO,
            wrap=tk.NONE,
            undo=True,
            maxundo=50,
            insertbackground="#00D4FF",  # Curseur cyan visible sur fond sombre
            selectbackground="#264F78",   # Sélection bleue visible
            selectforeground="#FFFFFF",
            borderwidth=0,
            highlightthickness=1,
            highlightbackground="#3C3C3C",
            highlightcolor="#0078D4",
            padx=12,
            pady=10,
        )
        self._text.grid(row=0, column=0, sticky="nsew")

        # Scrollbar verticale
        v_scrollbar = ttk.Scrollbar(
            body, orient=tk.VERTICAL, command=self._text.yview
        )
        v_scrollbar.grid(row=0, column=1, sticky="ns")

        # Scrollbar horizontale
        h_scrollbar = ttk.Scrollbar(
            body, orient=tk.HORIZONTAL, command=self._text.xview
        )
        h_scrollbar.grid(row=1, column=0, sticky="ew")

        # Liaison des scrollbars
        self._text.configure(
            yscrollcommand=v_scrollbar.set,
            xscrollcommand=h_scrollbar.set
        )

    def _configure_tags(self):
        """Configure les tags de coloration syntaxique."""
        for tag_name, color in SYNTAX.items():
            self._text.tag_configure(tag_name, foreground=color)

    def _bind_events(self):
        """Lie les événements clavier."""
        # Recoloration sur chaque frappe
        self._text.bind("<KeyRelease>", self._on_key_release)
        
        # Tab insère 4 espaces au lieu d'une tabulation
        self._text.bind("<Tab>", self._on_tab)

    def _on_key_release(self, event):
        """Déclenche la recoloration après chaque frappe."""
        self._highlight()

    def _on_tab(self, event):
        """Insère 4 espaces au lieu d'un caractère tabulation."""
        self._text.insert(tk.INSERT, "    ")
        return "break"  # Empêche le comportement par défaut

    def _highlight(self):
        """
        Applique la coloration syntaxique sur tout le contenu.
        Ordre : commentaires, chaînes, nombres, opérateurs, builtins, mots-clés.
        """
        content = self._text.get("1.0", tk.END)

        # Effacer tous les tags existants
        for tag_name in SYNTAX:
            self._text.tag_remove(tag_name, "1.0", tk.END)

        # 1. Commentaires : # jusqu'à fin de ligne
        self._apply_pattern(r"#[^\n]*", "comment")

        # 2. Chaînes : simples, doubles, triples (non-greedy)
        self._apply_pattern(r'""".*?"""', "string")
        self._apply_pattern(r"'''.*?'''", "string")
        self._apply_pattern(r'"[^"\n]*"', "string")
        self._apply_pattern(r"'[^'\n]*'", "string")

        # 3. Nombres : entiers, flottants, hexadécimaux
        self._apply_pattern(r"\b0x[0-9A-Fa-f]+\b", "number")
        self._apply_pattern(r"\b\d+\.?\d*\b", "number")

        # 4. Opérateurs
        self._apply_pattern(r"[+\-*/%=<>!&|^~@:]", "operator")

        # 5. Builtins (mots entiers uniquement)
        builtins_pattern = r"\b(" + "|".join(re.escape(b) for b in BUILTINS) + r")\b"
        self._apply_pattern(builtins_pattern, "builtin")

        # 6. Mots-clés Python (mots entiers uniquement)
        keywords_pattern = r"\b(" + "|".join(re.escape(k) for k in KEYWORDS) + r")\b"
        self._apply_pattern(keywords_pattern, "keyword")

    def _apply_pattern(self, pattern: str, tag: str):
        """
        Applique un tag aux occurrences du pattern regex.
        
        Args:
            pattern: Expression régulière à rechercher
            tag: Nom du tag à appliquer
        """
        content = self._text.get("1.0", tk.END)
        
        for match in re.finditer(pattern, content, re.DOTALL):
            start_idx = self._index_from_offset(match.start())
            end_idx = self._index_from_offset(match.end())
            self._text.tag_add(tag, start_idx, end_idx)

    def _index_from_offset(self, offset: int) -> str:
        """
        Convertit un offset caractère en index Tkinter "ligne.colonne".
        
        Args:
            offset: Position en caractères depuis le début
        
        Returns:
            Index au format Tkinter "1.0", "2.5", etc.
        """
        return f"1.0+{offset}c"

    def get_code(self) -> str:
        """
        Retourne le contenu complet sans le saut de ligne final.
        
        Returns:
            Code Python sous forme de chaîne
        """
        content = self._text.get("1.0", tk.END)
        # Tkinter ajoute toujours un \n final, on le retire
        if content.endswith("\n"):
            content = content[:-1]
        return content

    def set_code(self, code: str):
        """
        Remplace intégralement le contenu et recolorise.
        
        Args:
            code: Nouveau code à afficher
        """
        self._text.delete("1.0", tk.END)
        self._text.insert("1.0", code)
        self._highlight()

    def clear(self):
        """Vide le contenu et réinitialise les tags."""
        self._text.delete("1.0", tk.END)
        for tag_name in SYNTAX:
            self._text.tag_remove(tag_name, "1.0", tk.END)

    def set_title(self, title: str):
        """
        Met à jour le label d'en-tête.
        
        Args:
            title: Nom du fichier ou titre à afficher
        """
        self._title_label.configure(text=title)
