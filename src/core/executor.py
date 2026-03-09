"""
Moteur d'exécution de code Python arbitraire.
Module Core pur : aucun widget, aucun import tkinter.
"""

import traceback
import builtins


class CodeExecutor:
    """
    Exécute du code Python arbitraire dans un Frame Tkinter contrôlé.
    Le Frame de rendu est reçu en paramètre, jamais importé.
    """

    def __init__(self):
        """Initialise l'exécuteur sans dépendance."""
        self._on_before_run = None

    def set_on_before_run(self, callback):
        """
        Enregistre un callback appelé juste avant chaque exécution.
        
        Args:
            callback: Fonction sans argument (ex: vider la console)
        """
        self._on_before_run = callback

    def run(self, code: str, render_frame) -> tuple:
        """
        Exécute le code Python dans le Frame de rendu fourni.
        
        Args:
            code: Code Python sous forme de chaîne
            render_frame: Widget Frame Tkinter servant de conteneur
        
        Returns:
            Tuple (succès: bool, message: str)
        """
        # 1. Appeler le callback before_run s'il est défini
        if self._on_before_run is not None:
            self._on_before_run()

        # 2. Détruire tous les widgets enfants du Frame de rendu
        for widget in render_frame.winfo_children():
            widget.destroy()

        # 3. Vérifier si le code est vide
        if not code or not code.strip():
            return (False, "Le code est vide. Écrivez du code Python/Tkinter avant de lancer.")

        # 4. Construire le namespace d'exécution
        # Import tardif pour injecter dans le namespace sans dépendance module
        import tkinter as tk
        import tkinter.ttk as ttk_module

        namespace = {
            "tk": tk,
            "ttk": ttk_module,
            "root": render_frame,
            "__builtins__": builtins,
        }

        # 5-9. Exécuter le code avec gestion des erreurs
        try:
            exec(code, namespace)
            return (True, "Code exécuté avec succès.")

        except SyntaxError as e:
            # 7. Format lisible pour SyntaxError
            line_num = e.lineno if e.lineno else "?"
            line_text = e.text.strip() if e.text else "(ligne non disponible)"
            error_msg = e.msg if e.msg else str(e)
            
            message = (
                f"Erreur de syntaxe à la ligne {line_num}:\n"
                f"  {line_text}\n"
                f"  {error_msg}"
            )
            return (False, message)

        except SystemExit:
            # 9. Intercepter SystemExit pour ne pas fermer l'app principale
            return (False, "L'exécution a été interrompue par sys.exit().")

        except BaseException as e:
            # 8. Toute autre exception avec traceback complet
            tb = traceback.format_exc()
            return (False, f"Erreur d'exécution:\n{tb}")
