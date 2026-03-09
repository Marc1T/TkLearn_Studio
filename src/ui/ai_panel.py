"""
Fenêtre d'interface pour l'assistant Mistral AI.
Module View : gère l'affichage et le threading des appels réseau.
"""

import threading
import tkinter as tk
from tkinter import ttk

from src.utils.constants import (
    COLOR_BG_AI_PANEL,
    COLOR_BG_EDITOR,
    COLOR_FG_EDITOR,
    COLOR_ERROR,
    COLOR_SUCCESS,
    FONT_MONO,
    FONT_UI,
    FONT_UI_BOLD,
)


class AIPanel:
    """
    Fenêtre séparée pour la correction et génération de code via Mistral AI.
    Les appels réseau s'exécutent dans un thread séparé.
    """

    def __init__(self, parent, root_window, ai_client):
        """
        Initialise la fenêtre IA.
        
        Args:
            parent: Widget parent (non utilisé, gardé pour compatibilité)
            root_window: Fenêtre principale pour root.after()
            ai_client: Instance de MistralClient fournie par le Controller
        """
        self._root = root_window
        self._ai_client = ai_client
        self._mode = "correct"
        self._on_apply = None
        self._current_code = ""
        self._get_editor_code = None
        self._window = None

    def _create_window(self, mode: str):
        """Crée la fenêtre Toplevel."""
        if self._window is not None:
            self._window.destroy()
        
        self._window = tk.Toplevel(self._root)
        self._window.title("Assistant IA - Correction" if mode == "correct" else "Assistant IA - Génération")
        self._window.geometry("650x600")
        self._window.minsize(550, 450)
        self._window.configure(bg=COLOR_BG_AI_PANEL)
        
        # Fenêtre NON modale - permet de basculer entre les fenêtres
        # Mais reste liée à la fenêtre principale
        self._window.transient(self._root)
        
        # Garder la fenêtre au premier plan (optionnel, peut être désactivé)
        self._window.attributes("-topmost", False)
        
        # Fermeture propre
        self._window.protocol("WM_DELETE_WINDOW", self.hide)
        
        # Centrer la fenêtre par rapport à la fenêtre principale
        self._center_window()
        
        self._setup_ui()

    def _center_window(self):
        """Centre la fenêtre IA par rapport à la fenêtre principale."""
        self._window.update_idletasks()
        
        # Dimensions de la fenêtre principale
        main_x = self._root.winfo_x()
        main_y = self._root.winfo_y()
        main_w = self._root.winfo_width()
        main_h = self._root.winfo_height()
        
        # Dimensions de la fenêtre IA
        win_w = self._window.winfo_width()
        win_h = self._window.winfo_height()
        
        # Calculer la position centrée
        x = main_x + (main_w - win_w) // 2
        y = main_y + (main_h - win_h) // 2
        
        self._window.geometry(f"+{x}+{y}")

    def _setup_ui(self):
        """Configure le layout de la fenêtre."""
        main_frame = ttk.Frame(self._window, style="AIPanel.TFrame")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Titre
        self._title_label = ttk.Label(
            main_frame,
            text="Assistant IA",
            style="AIHeader.TLabel",
            font=("Segoe UI", 14, "bold")
        )
        self._title_label.pack(anchor=tk.W, pady=(0, 15))
        
        # Zone de description (pour le mode generate)
        self._desc_frame = ttk.Frame(main_frame, style="AIPanel.TFrame")
        
        ttk.Label(
            self._desc_frame,
            text="Décrivez ce que vous voulez créer :",
            style="AI.TLabel",
            font=FONT_UI_BOLD
        ).pack(anchor=tk.W, pady=(0, 5))
        
        self._desc_text = tk.Text(
            self._desc_frame,
            height=4,
            font=FONT_MONO,
            wrap=tk.WORD,
            relief=tk.FLAT,
            borderwidth=1,
            highlightthickness=1,
            highlightbackground="#CCCCCC"
        )
        self._desc_text.pack(fill=tk.X, pady=(0, 10))
        
        # Frame pour bouton d'action et progression
        self._action_frame = ttk.Frame(main_frame, style="AIPanel.TFrame")
        self._action_frame.pack(fill=tk.X, pady=10)
        
        self._btn_action = ttk.Button(
            self._action_frame,
            text="Analyser",
            style="AIAction.TButton",
            command=self._start_ai_call
        )
        self._btn_action.pack(side=tk.LEFT)
        
        # Barre de progression
        self._progress = ttk.Progressbar(
            self._action_frame,
            mode="indeterminate",
            length=200
        )
        
        # Bouton Copier le code (à côté de Analyser/Générer)
        self._btn_copy = ttk.Button(
            self._action_frame,
            text="Copier le code",
            style="Toolbar.TButton",
            command=self._copy_code,
            width=14,
            state=tk.DISABLED
        )
        self._btn_copy.pack(side=tk.LEFT, padx=(15, 5))
        
        # Bouton Insérer dans l'éditeur
        self._btn_apply = ttk.Button(
            self._action_frame,
            text="Insérer dans l'éditeur",
            style="AIApply.TButton",
            command=self._apply_code,
            width=20,
            state=tk.DISABLED
        )
        self._btn_apply.pack(side=tk.LEFT, padx=5)
        
        # Séparateur
        ttk.Separator(main_frame, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=10)
        
        # Zone de résultat
        result_label = ttk.Label(
            main_frame,
            text="Code résultant :",
            style="AI.TLabel",
            font=FONT_UI_BOLD
        )
        result_label.pack(anchor=tk.W, pady=(0, 5))
        
        # Frame pour le Text + Scrollbar
        result_container = ttk.Frame(main_frame)
        result_container.pack(fill=tk.BOTH, expand=True)
        result_container.columnconfigure(0, weight=1)
        result_container.rowconfigure(0, weight=1)
        
        self._result_text = tk.Text(
            result_container,
            bg=COLOR_BG_EDITOR,
            fg=COLOR_FG_EDITOR,
            font=FONT_MONO,
            wrap=tk.NONE,
            state=tk.DISABLED,
            relief=tk.FLAT,
            borderwidth=0,
            padx=10,
            pady=10
        )
        self._result_text.grid(row=0, column=0, sticky="nsew")
        
        # Scrollbars
        v_scroll = ttk.Scrollbar(result_container, orient=tk.VERTICAL, command=self._result_text.yview)
        v_scroll.grid(row=0, column=1, sticky="ns")
        h_scroll = ttk.Scrollbar(result_container, orient=tk.HORIZONTAL, command=self._result_text.xview)
        h_scroll.grid(row=1, column=0, sticky="ew")
        
        self._result_text.configure(yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)
        
        # Tags de couleur
        self._result_text.tag_configure("error", foreground=COLOR_ERROR)
        self._result_text.tag_configure("success", foreground=COLOR_SUCCESS)
        
        # Zone d'infos sur les corrections
        self._info_frame = ttk.Frame(main_frame, style="AIPanel.TFrame")
        self._info_label = ttk.Label(
            self._info_frame,
            text="",
            style="AI.TLabel",
            font=FONT_UI,
            wraplength=600,
            justify=tk.LEFT
        )
        self._info_label.pack(fill=tk.X, pady=5)
        
        # Séparateur avant les boutons
        ttk.Separator(main_frame, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=(10, 0))
        
        # Frame pour le bouton Fermer
        btn_frame = ttk.Frame(main_frame, style="AIPanel.TFrame")
        btn_frame.pack(fill=tk.X, pady=(15, 0))
        
        # Bouton Fermer (centré)
        ttk.Button(
            btn_frame,
            text="Fermer",
            style="Toolbar.TButton",
            command=self.hide,
            width=12
        ).pack(side=tk.LEFT)

    def _copy_code(self):
        """Copie le code dans le presse-papiers."""
        if self._current_code:
            self._window.clipboard_clear()
            self._window.clipboard_append(self._current_code)
            # Feedback visuel temporaire
            original_text = self._btn_copy.cget("text")
            self._btn_copy.configure(text="Copié !")
            self._window.after(1500, lambda: self._btn_copy.configure(text=original_text))

    def set_on_apply(self, callback):
        """
        Enregistre le callback pour l'insertion du code.
        
        Args:
            callback: Fonction recevant le code sous forme de chaîne
        """
        self._on_apply = callback

    def set_get_editor_code(self, callback):
        """
        Enregistre le callback pour récupérer le code de l'éditeur.
        
        Args:
            callback: Fonction retournant le code actuel de l'éditeur
        """
        self._get_editor_code = callback

    def show(self, mode: str = "correct"):
        """
        Affiche la fenêtre dans le mode spécifié.
        
        Args:
            mode: 'correct' pour correction, 'generate' pour génération
        """
        self._mode = mode
        
        # Créer la fenêtre
        self._create_window(mode)
        
        # Réinitialiser l'interface
        self._clear_result()
        
        if mode == "correct":
            self._title_label.configure(text="Correction de code")
            self._btn_action.configure(text="Analyser le code")
            self._desc_frame.pack_forget()
        else:
            self._title_label.configure(text="Génération de code")
            self._btn_action.configure(text="Générer le code")
            self._desc_frame.pack(fill=tk.X, pady=(0, 10), before=self._action_frame)
            self._desc_text.delete("1.0", tk.END)
            self._desc_text.focus_set()
        
        # Vérifier la disponibilité de l'IA
        if not self._ai_client.is_available:
            self._show_error(self._ai_client.get_error_message())
            self._btn_action.configure(state=tk.DISABLED)
        else:
            self._btn_action.configure(state=tk.NORMAL)

    def hide(self):
        """Ferme la fenêtre."""
        if self._window is not None:
            self._window.destroy()
            self._window = None

    def _start_ai_call(self):
        """
        Démarre l'appel API dans un thread séparé.
        """
        # Désactiver le bouton
        self._btn_action.configure(state=tk.DISABLED)
        
        # Afficher et démarrer la barre de progression
        self._progress.pack(side=tk.LEFT, padx=15)
        self._progress.start(10)
        
        # Vider le résultat et désactiver les boutons d'action
        self._clear_result()
        self._btn_copy.configure(state=tk.DISABLED)
        self._btn_apply.configure(state=tk.DISABLED)
        self._info_frame.pack_forget()
        
        # Démarrer le thread
        thread = threading.Thread(target=self._ai_call_thread, daemon=True)
        thread.start()

    def _ai_call_thread(self):
        """
        Exécute l'appel API dans un thread séparé.
        """
        if self._mode == "correct":
            # Récupérer le code de l'éditeur
            if self._get_editor_code:
                code = self._get_editor_code()
            else:
                code = ""
            result = self._ai_client.correct_code(code)
        else:
            description = self._desc_text.get("1.0", tk.END).strip()
            if not description:
                result = {"error": "Veuillez entrer une description."}
            else:
                result = self._ai_client.generate_code(description)
        
        # Retourner au thread principal via after()
        self._root.after(0, self._on_ai_result, result)

    def _on_ai_result(self, result: dict):
        """
        Traite le résultat de l'appel API dans le thread principal.
        
        Args:
            result: Dictionnaire retourné par MistralClient
        """
        # Vérifier que la fenêtre existe encore
        if self._window is None:
            return
        
        # Arrêter et masquer la barre de progression
        self._progress.stop()
        self._progress.pack_forget()
        
        # Réactiver le bouton
        self._btn_action.configure(state=tk.NORMAL)
        
        if "error" in result:
            self._show_error(result["error"])
        else:
            if self._mode == "correct":
                code = result.get("corrected_code", "")
                corrections = result.get("corrections", [])
                has_errors = result.get("has_errors", False)
                
                self._show_code(code)
                
                # Afficher les informations de correction
                if corrections:
                    info_text = "Corrections effectuées :\n" + "\n".join(
                        f"  - {c}" for c in corrections
                    )
                    self._info_label.configure(text=info_text, foreground=COLOR_SUCCESS)
                    self._info_frame.pack(fill=tk.X, pady=5)
                elif not has_errors:
                    self._info_label.configure(text="Aucune erreur détectée dans le code.", foreground=COLOR_SUCCESS)
                    self._info_frame.pack(fill=tk.X, pady=5)
                
                self._current_code = code
            else:
                code = result.get("generated_code", "")
                desc = result.get("description", "")
                
                self._show_code(code)
                
                if desc:
                    self._info_label.configure(text=f"Description : {desc}", foreground=COLOR_SUCCESS)
                    self._info_frame.pack(fill=tk.X, pady=5)
                
                self._current_code = code
            
            # Activer les boutons d'action (Copier + Insérer)
            if self._current_code:
                self._btn_copy.configure(state=tk.NORMAL)
                self._btn_apply.configure(state=tk.NORMAL)

    def _show_code(self, code: str):
        """
        Affiche le code dans la zone de résultat.
        
        Args:
            code: Code à afficher
        """
        if self._window is None:
            return
        self._result_text.configure(state=tk.NORMAL)
        self._result_text.delete("1.0", tk.END)
        self._result_text.insert("1.0", code)
        self._result_text.configure(state=tk.DISABLED)

    def _show_error(self, message: str):
        """
        Affiche un message d'erreur dans la zone de résultat.
        
        Args:
            message: Message d'erreur à afficher
        """
        if self._window is None:
            return
        self._result_text.configure(state=tk.NORMAL)
        self._result_text.delete("1.0", tk.END)
        self._result_text.insert("1.0", message, "error")
        self._result_text.configure(state=tk.DISABLED)

    def _clear_result(self):
        """Vide la zone de résultat."""
        if self._window is None:
            return
        self._result_text.configure(state=tk.NORMAL)
        self._result_text.delete("1.0", tk.END)
        self._result_text.configure(state=tk.DISABLED)

    def _apply_code(self):
        """Applique le code résultant via le callback Controller."""
        if self._on_apply and self._current_code:
            self._on_apply(self._current_code)
            self.hide()
