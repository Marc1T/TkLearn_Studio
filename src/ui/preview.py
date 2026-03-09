"""
Zone de prévisualisation du rendu graphique.
Module View pur : héberge le Frame de rendu sans logique d'exécution.
"""

import tkinter as tk
from tkinter import ttk

from src.utils.constants import COLOR_BG_PREVIEW
from src.utils.helpers import load_icon


class PreviewZone(ttk.Frame):
    """
    Zone hébergeant le Frame de rendu pour l'exécution du code étudiant.
    Ne contient aucune logique d'exécution.
    """

    def __init__(self, parent):
        """
        Initialise la zone de prévisualisation.
        
        Args:
            parent: Widget parent
        """
        super().__init__(parent)
        
        self._on_run_requested = None
        self._setup_ui()

    def _setup_ui(self):
        """Configure le layout interne de la preview."""
        # En-tête avec icône et label
        header = ttk.Frame(self)
        header.pack(fill=tk.X, pady=(0, 4))

        # Tentative de chargement de l'icône
        self._icon = load_icon("eye.png")
        if self._icon:
            icon_label = ttk.Label(header, image=self._icon)
            icon_label.pack(side=tk.LEFT, padx=(8, 2))

        # Titre avec emoji si pas d'icône
        title_text = "👁️ Aperçu" if not self._icon else "Aperçu"
        ttk.Label(header, text=title_text, style="PreviewHeader.TLabel").pack(
            side=tk.LEFT, padx=5
        )
        
        # Ligne de séparation subtile
        separator = ttk.Separator(self, orient=tk.HORIZONTAL)
        separator.pack(fill=tk.X, pady=(0, 2))

        # Corps : Frame de rendu blanc avec bordure subtile
        self._render_area = tk.Frame(
            self,
            bg=COLOR_BG_PREVIEW,
            borderwidth=1,
            highlightthickness=1,
            highlightbackground="#E0E0E0",
            highlightcolor="#0078D4",
            relief="flat"
        )
        self._render_area.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)

    def set_on_run_requested(self, callback):
        """
        Enregistre le callback du Controller pour les demandes d'exécution.
        
        Args:
            callback: Fonction recevant le render_area en argument
        """
        self._on_run_requested = callback

    def get_render_area(self) -> tk.Frame:
        """
        Retourne le Frame de rendu pour l'exécution.
        
        Returns:
            tk.Frame servant de conteneur pour le code étudiant
        """
        return self._render_area

    def request_run(self):
        """
        Déclenche une demande d'exécution via le callback Controller.
        Appelé par le Controller lors d'un clic sur "Lancer" ou F5.
        """
        if self._on_run_requested is not None:
            self._on_run_requested(self._render_area)
