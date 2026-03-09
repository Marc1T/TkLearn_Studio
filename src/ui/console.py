"""
Zone de console pour l'affichage des logs.
Module View pur : uniquement de l'affichage Tkinter.
"""

import tkinter as tk
from tkinter import ttk

from src.utils.constants import (
    COLOR_BG_CONSOLE,
    COLOR_FG_CONSOLE,
    COLOR_SUCCESS,
    COLOR_ERROR,
    COLOR_WARNING,
    COLOR_INFO,
    FONT_MONO_CONSOLE,
    CONSOLE_MAX_LINES,
    CONSOLE_TIMESTAMP_ENABLED,
)
from src.utils.helpers import format_timestamp


class ConsoleZone(ttk.Frame):
    """
    Zone de texte défilante en lecture seule pour afficher les logs.
    """

    def __init__(self, parent, on_clear=None):
        """
        Initialise la console.
        
        Args:
            parent: Widget parent
            on_clear: Callback optionnel appelé lors du clic sur Effacer
        """
        super().__init__(parent)
        
        self._on_clear = on_clear
        self._setup_ui()
        self._configure_tags()

    def _setup_ui(self):
        """Configure le layout interne de la console."""
        # En-tête avec label et bouton
        header = ttk.Frame(self, style="ConsoleHeader.TFrame")
        header.pack(fill=tk.X, pady=(0, 2))

        ttk.Label(header, text="💻 Console", style="ConsoleHeader.TLabel").pack(
            side=tk.LEFT, padx=8
        )

        self._btn_clear = ttk.Button(
            header,
            text="🗑️ Effacer",
            style="Console.TButton",
            command=self._handle_clear,
        )
        self._btn_clear.pack(side=tk.RIGHT, padx=8)

        # Corps : Text + Scrollbar en grid
        body = ttk.Frame(self)
        body.pack(fill=tk.BOTH, expand=True)
        body.columnconfigure(0, weight=1)
        body.rowconfigure(0, weight=1)

        self._text = tk.Text(
            body,
            bg=COLOR_BG_CONSOLE,
            fg=COLOR_FG_CONSOLE,
            font=FONT_MONO_CONSOLE,
            wrap=tk.WORD,
            state=tk.DISABLED,
            borderwidth=0,
            highlightthickness=1,
            highlightbackground="#333333",
            highlightcolor="#0078D4",
            padx=10,
            pady=8,
        )
        self._text.grid(row=0, column=0, sticky="nsew")

        scrollbar = ttk.Scrollbar(body, orient=tk.VERTICAL, command=self._text.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")

        self._text.configure(yscrollcommand=scrollbar.set)

    def _configure_tags(self):
        """Configure les tags de couleur une seule fois."""
        self._text.tag_configure("info", foreground=COLOR_INFO)
        self._text.tag_configure("success", foreground=COLOR_SUCCESS)
        self._text.tag_configure("warning", foreground=COLOR_WARNING)
        self._text.tag_configure("error", foreground=COLOR_ERROR)

    def _handle_clear(self):
        """Gère le clic sur le bouton Effacer."""
        self.clear()
        if self._on_clear is not None:
            self._on_clear()

    def _write(self, prefix: str, message: str, tag: str):
        """
        Écrit un message dans la console avec le tag spécifié.
        
        Args:
            prefix: Préfixe du niveau (ex: [INFO])
            message: Contenu du message
            tag: Nom du tag de couleur
        """
        # Construire la ligne complète
        if CONSOLE_TIMESTAMP_ENABLED:
            timestamp = format_timestamp()
            line = f"{timestamp} {prefix} {message}\n"
        else:
            line = f"{prefix} {message}\n"

        # Activer temporairement pour écrire
        self._text.configure(state=tk.NORMAL)
        self._text.insert(tk.END, line, tag)
        
        # Limiter le nombre de lignes
        self._trim_excess_lines()
        
        # Repasser en lecture seule et auto-scroll
        self._text.configure(state=tk.DISABLED)
        self._text.see(tk.END)

    def _trim_excess_lines(self):
        """Supprime les lignes excédentaires si nécessaire."""
        line_count = int(self._text.index("end-1c").split(".")[0])
        
        if line_count > CONSOLE_MAX_LINES:
            excess = line_count - CONSOLE_MAX_LINES
            self._text.delete("1.0", f"{excess + 1}.0")

    def log_info(self, message: str):
        """
        Affiche un message de niveau info.
        
        Args:
            message: Contenu du message
        """
        self._write("[INFO]", message, "info")

    def log_success(self, message: str):
        """
        Affiche un message de niveau succès.
        
        Args:
            message: Contenu du message
        """
        self._write("[ OK ]", message, "success")

    def log_warning(self, message: str):
        """
        Affiche un message de niveau avertissement.
        
        Args:
            message: Contenu du message
        """
        self._write("[WARN]", message, "warning")

    def log_error(self, message: str):
        """
        Affiche un message de niveau erreur.
        Supporte les messages multi-lignes (traceback).
        
        Args:
            message: Contenu du message (peut être multi-ligne)
        """
        self._write("[ERR ]", message, "error")

    def clear(self):
        """Efface tout le contenu de la console."""
        self._text.configure(state=tk.NORMAL)
        self._text.delete("1.0", tk.END)
        self._text.configure(state=tk.DISABLED)
