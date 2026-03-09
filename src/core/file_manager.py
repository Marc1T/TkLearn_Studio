"""
Gestionnaire de fichiers pour l'ouverture et la sauvegarde.
Module Core : utilise uniquement des boîtes de dialogue, aucun widget permanent.
"""

from tkinter import filedialog


class FileManager:
    """
    Gère l'ouverture et la sauvegarde de fichiers .py.
    Mémorise le chemin courant pour la sauvegarde directe.
    """

    def __init__(self):
        """Initialise le gestionnaire sans fichier ouvert."""
        self._current_filepath = None

    @property
    def current_filepath(self) -> str:
        """Retourne le chemin du fichier actuellement ouvert."""
        return self._current_filepath

    def new_file(self) -> bool:
        """
        Prépare un nouveau fichier.
        
        Returns:
            True pour signaler au Controller de vider l'éditeur
        """
        self._current_filepath = None
        return True

    def open_file(self) -> str:
        """
        Ouvre une boîte de dialogue et lit le fichier sélectionné.
        
        Returns:
            Contenu du fichier ou None si annulé/erreur
        """
        filepath = filedialog.askopenfilename(
            title="Ouvrir un fichier Python",
            filetypes=[
                ("Fichiers Python", "*.py"),
                ("Tous les fichiers", "*.*")
            ],
            defaultextension=".py"
        )
        
        if not filepath:
            return None
        
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
            self._current_filepath = filepath
            return content
        except Exception:
            return None

    def save_file(self, content: str) -> str:
        """
        Sauvegarde le contenu dans le fichier courant ou délègue à save_as.
        
        Args:
            content: Contenu à sauvegarder
        
        Returns:
            Chemin utilisé ou None si annulé/erreur
        """
        if self._current_filepath:
            try:
                with open(self._current_filepath, "w", encoding="utf-8") as f:
                    f.write(content)
                return self._current_filepath
            except Exception:
                return None
        else:
            return self.save_as(content)

    def save_as(self, content: str) -> str:
        """
        Ouvre une boîte de dialogue et sauvegarde le fichier.
        
        Args:
            content: Contenu à sauvegarder
        
        Returns:
            Chemin utilisé ou None si annulé/erreur
        """
        filepath = filedialog.asksaveasfilename(
            title="Enregistrer sous",
            filetypes=[
                ("Fichiers Python", "*.py"),
                ("Tous les fichiers", "*.*")
            ],
            defaultextension=".py"
        )
        
        if not filepath:
            return None
        
        try:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)
            self._current_filepath = filepath
            return filepath
        except Exception:
            return None

    def get_filename(self) -> str:
        """
        Retourne le nom du fichier courant sans le chemin.
        
        Returns:
            Nom du fichier ou None si aucun fichier ouvert
        """
        if self._current_filepath:
            import os
            return os.path.basename(self._current_filepath)
        return None
