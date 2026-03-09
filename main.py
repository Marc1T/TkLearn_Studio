"""
TkLearn Studio — Application principale
Contrôleur MVC : instancie tous les modules, définit le style, câble les événements.
"""

import tkinter as tk
from tkinter import ttk, colorchooser

from src.utils.constants import (
    APP_TITLE,
    APP_VERSION,
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    WINDOW_MIN_WIDTH,
    WINDOW_MIN_HEIGHT,
    COLOR_BG_MAIN,
    COLOR_BG_TOOLBAR,
    COLOR_BG_CONSOLE,
    COLOR_FG_CONSOLE,
    COLOR_ACCENT,
    COLOR_ACCENT_HOVER,
    COLOR_BORDER,
    FONT_UI,
    FONT_UI_BOLD,
)
from src.utils.helpers import load_icon, truncate_text, create_tooltip

from src.ui.editor import EditorZone
from src.ui.preview import PreviewZone
from src.ui.console import ConsoleZone
from src.ui.menus import MenuBar
from src.ui.ai_panel import AIPanel

from src.core.executor import CodeExecutor
from src.core.file_manager import FileManager
from src.core.lesson_loader import LessonLoader
from src.core.ai_client import MistralClient


class TkLearnApp:
    """
    Contrôleur principal de TkLearn Studio.
    Assemble tous les modules et gère le flux de données.
    """

    def __init__(self):
        """Initialise l'application."""
        self._root = tk.Tk()
        self._root.title(f"{APP_TITLE} v{APP_VERSION} — Sans titre")
        self._root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self._root.minsize(WINDOW_MIN_WIDTH, WINDOW_MIN_HEIGHT)
        
        # État interne
        self._is_modified = False
        
        # Initialiser les modules Core
        self._executor = CodeExecutor()
        self._file_manager = FileManager()
        self._lesson_loader = LessonLoader()
        self._ai_client = MistralClient()
        
        # Configurer le callback before_run de l'executor
        self._executor.set_on_before_run(self._on_before_run)
        
        # Configurer le style global AVANT tout widget
        self._setup_styles()
        
        # Charger les icônes
        self._load_icons()
        
        # Construire l'interface
        self._build_menu()
        self._build_toolbar()
        self._build_main_area()
        self._build_console()
        self._build_ai_panel()
        
        # Câbler les raccourcis clavier
        self._bind_shortcuts()
        
        # Vérifier la disponibilité de l'IA au démarrage
        self._check_ai_availability()
        
        # Afficher le message de bienvenue et le code de démarrage
        self._show_welcome()

    def _show_welcome(self):
        """Affiche un message de bienvenue et un exemple de code."""
        # Message de bienvenue dans la console
        self._console.log_info("╔════════════════════════════════════════════════╗")
        self._console.log_info("║  🎓 Bienvenue dans TkLearn Studio !            ║")
        self._console.log_info("╚════════════════════════════════════════════════╝")
        self._console.log_info("Appuyez sur F5 ou cliquez sur 'Lancer' pour exécuter votre code.")
        self._console.log_info("Utilisez le menu 'Leçons' pour découvrir les widgets Tkinter.")
        
        # Code de démarrage dans l'éditeur
        starter_code = '''# 🎓 Bienvenue dans TkLearn Studio !
# Cliquez sur "Lancer" (F5) pour exécuter ce code

import tkinter as tk

# Créer un label de bienvenue
label = tk.Label(
    root,
    text="Bonjour, TkLearn Studio ! 🚀",
    font=("Segoe UI", 16, "bold"),
    fg="#0078D4",
    pady=20
)
label.pack()

# Créer un bouton interactif
def on_click():
    label.config(text="Bravo ! Vous avez cliqué ! 🎉")

bouton = tk.Button(
    root,
    text="Cliquez-moi !",
    font=("Segoe UI", 12),
    bg="#28A745",
    fg="white",
    padx=20,
    pady=10,
    command=on_click
)
bouton.pack(pady=10)
'''
        self._editor.set_code(starter_code)
        self._is_modified = False
        self._update_title()

    def _setup_styles(self):
        """Configure les styles ttk globaux."""
        style = ttk.Style()
        
        # Utiliser le thème 'clam' qui supporte les couleurs personnalisées
        # (Le thème Windows par défaut ignore background sur les boutons)
        style.theme_use("clam")
        
        # Style de base pour tous les Frame
        style.configure("TFrame", background=COLOR_BG_MAIN)
        
        # Toolbar
        style.configure(
            "Toolbar.TFrame",
            background=COLOR_BG_TOOLBAR
        )
        
        # Bouton standard de la toolbar
        style.configure(
            "Toolbar.TButton",
            font=FONT_UI_BOLD,
            padding=(10, 5),
            background=COLOR_BG_TOOLBAR,
            foreground="#333333",
            bordercolor=COLOR_BORDER,
            lightcolor=COLOR_BG_TOOLBAR,
            darkcolor=COLOR_BORDER
        )
        style.map(
            "Toolbar.TButton",
            background=[("active", COLOR_ACCENT), ("pressed", COLOR_ACCENT_HOVER)],
            foreground=[("active", "white"), ("pressed", "white")]
        )
        
        # Bouton Lancer (accentué en bleu)
        style.configure(
            "Run.TButton",
            font=FONT_UI_BOLD,
            padding=(12, 6),
            background=COLOR_ACCENT,
            foreground="white",
            bordercolor=COLOR_ACCENT_HOVER,
            lightcolor=COLOR_ACCENT,
            darkcolor=COLOR_ACCENT_HOVER
        )
        style.map(
            "Run.TButton",
            background=[("active", COLOR_ACCENT_HOVER), ("pressed", COLOR_ACCENT_HOVER)],
            foreground=[("active", "white"), ("pressed", "white")]
        )
        
        # Bouton compact pour la console
        style.configure(
            "Console.TButton",
            font=FONT_UI,
            padding=(6, 3),
            background="#2A2A2A",
            foreground=COLOR_FG_CONSOLE,
            bordercolor="#444444"
        )
        style.map(
            "Console.TButton",
            background=[("active", "#444444")],
            foreground=[("active", "white")]
        )
        
        # En-tête de console
        style.configure(
            "ConsoleHeader.TFrame",
            background="#1A1A1A"
        )
        style.configure(
            "ConsoleHeader.TLabel",
            font=FONT_UI_BOLD,
            background="#1A1A1A",
            foreground=COLOR_FG_CONSOLE
        )
        
        # Barre de statut
        style.configure(
            "StatusBar.TFrame",
            background="#E8E8E8"
        )
        
        # Titres des panneaux Editor et Preview
        style.configure(
            "EditorHeader.TLabel",
            font=FONT_UI_BOLD,
            foreground="#333333"
        )
        style.configure(
            "PreviewHeader.TLabel",
            font=FONT_UI_BOLD
        )
        
        # Style pour le panneau IA
        style.configure(
            "AIPanel.TFrame",
            background="#E3F2FD"
        )
        style.configure(
            "AIHeader.TLabel",
            font=FONT_UI_BOLD,
            background="#E3F2FD"
        )
        style.configure(
            "AI.TLabel",
            background="#E3F2FD"
        )
        style.configure(
            "AIAction.TButton",
            font=FONT_UI_BOLD,
            padding=(10, 5),
            background=COLOR_ACCENT,
            foreground="white",
            bordercolor=COLOR_ACCENT_HOVER
        )
        style.map(
            "AIAction.TButton",
            background=[("active", COLOR_ACCENT_HOVER)],
            foreground=[("active", "white")]
        )
        style.configure(
            "AIApply.TButton",
            font=FONT_UI_BOLD,
            padding=(10, 5),
            background="#28A745",
            foreground="white",
            bordercolor="#1E7E34"
        )
        style.map(
            "AIApply.TButton",
            background=[("active", "#1E7E34")],
            foreground=[("active", "white")]
        )

    def _load_icons(self):
        """Charge les icônes de l'application."""
        self._icons = {
            "run": load_icon("run.png"),
            "clear": load_icon("clear.png"),
            "save": load_icon("save.png"),
            "load": load_icon("load.png"),
            "ai_correct": load_icon("ai_correct.png"),
            "ai_generate": load_icon("ai_generate.png"),
        }

    def _build_menu(self):
        """Construit la barre de menus."""
        callbacks = {
            "new_file": self._on_new_file,
            "open_file": self._on_open_file,
            "save_file": self._on_save_file,
            "save_as": self._on_save_as,
            "quit": self._root.quit,
            "load_lesson": self._on_load_lesson,
            "run_code": self._on_run,
            "reset_preview": self._on_reset_preview,
            "insert_color": self._on_insert_color,
            "ai_fix_code": self._on_show_ai_correct,
            "ai_generate_code": self._on_show_ai_generate,
        }
        
        self._menu_bar = MenuBar(self._root, callbacks)
        self._root.config(menu=self._menu_bar)

    def _build_toolbar(self):
        """Construit la barre d'outils."""
        self._toolbar = ttk.Frame(self._root, style="Toolbar.TFrame")
        self._toolbar.pack(fill=tk.X, padx=4, pady=4)
        
        # Fonction helper pour créer un bouton avec icône optionnelle
        def create_btn(text, style, icon_key, command, tooltip_text):
            icon = self._icons.get(icon_key)
            btn = ttk.Button(
                self._toolbar,
                text=text,
                style=style,
                command=command
            )
            if icon:
                btn.configure(image=icon, compound=tk.LEFT)
            btn.pack(side=tk.LEFT, padx=3)
            create_tooltip(btn, tooltip_text)
            return btn
        
        # Bouton Lancer
        self._btn_run = create_btn(
            "Lancer", "Run.TButton", "run", self._on_run,
            "Exécuter le code (F5)"
        )
        
        # Bouton Effacer éditeur
        self._btn_clear = create_btn(
            "Effacer", "Toolbar.TButton", "clear", self._on_clear_editor,
            "Effacer le contenu de l'éditeur"
        )
        
        # Bouton Sauvegarder
        self._btn_save = create_btn(
            "Sauvegarder", "Toolbar.TButton", "save", self._on_save_file,
            "Enregistrer le fichier (Ctrl+S)"
        )
        
        # Bouton Charger leçon
        self._btn_load = create_btn(
            "Leçon", "Toolbar.TButton", "load", self._show_lesson_menu,
            "Choisir une leçon d'apprentissage"
        )
        
        # Séparateur visuel
        ttk.Separator(self._toolbar, orient=tk.VERTICAL).pack(
            side=tk.LEFT, fill=tk.Y, padx=12, pady=5
        )
        
        # Bouton Corriger IA
        self._btn_ai_correct = create_btn(
            "Corriger IA", "Toolbar.TButton", "ai_correct", self._on_show_ai_correct,
            "Analyser et corriger le code avec l'IA (Ctrl+E)"
        )
        
        # Bouton Générer IA
        self._btn_ai_generate = create_btn(
            "Générer IA", "Toolbar.TButton", "ai_generate", self._on_show_ai_generate,
            "Générer du code avec l'IA (Ctrl+G)"
        )

    def _build_main_area(self):
        """Construit la zone centrale avec éditeur et preview."""
        # Container pour la zone centrale
        self._main_container = ttk.Frame(self._root)
        self._main_container.pack(fill=tk.BOTH, expand=True, padx=2)
        
        # PanedWindow horizontal
        self._paned = ttk.PanedWindow(self._main_container, orient=tk.HORIZONTAL)
        self._paned.pack(fill=tk.BOTH, expand=True)
        
        # Zone éditeur (gauche)
        self._editor = EditorZone(self._paned)
        self._paned.add(self._editor, weight=1)
        
        # Zone preview (droite)
        self._preview = PreviewZone(self._paned)
        self._paned.add(self._preview, weight=1)
        
        # Lier les modifications de l'éditeur pour le titre dynamique
        self._editor._text.bind("<<Modified>>", self._on_editor_modified)

    def _build_console(self):
        """Construit la zone console en bas."""
        # Frame conteneur pour la console avec une hauteur plus confortable
        self._console_frame = ttk.Frame(self._root)
        self._console_frame.pack(fill=tk.X, padx=4, pady=(2, 0))
        
        self._console = ConsoleZone(self._console_frame, on_clear=self._on_console_cleared)
        self._console.pack(fill=tk.BOTH, expand=True)
        self._console.configure(height=180)
        
        # Barre de statut en bas
        self._build_status_bar()
    
    def _build_status_bar(self):
        """Construit la barre de statut en bas de la fenêtre."""
        self._status_bar = ttk.Frame(self._root, style="StatusBar.TFrame")
        self._status_bar.pack(fill=tk.X, side=tk.BOTTOM)
        
        # Label de statut principal (gauche)
        self._status_label = tk.Label(
            self._status_bar,
            text="Prêt",
            anchor=tk.W,
            bg="#E8E8E8",
            fg="#555555",
            font=("Segoe UI", 9),
            padx=10,
            pady=3
        )
        self._status_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Indicateur IA (droite)
        ai_status = "✔ IA activée" if self._ai_client.is_available else "✗ IA indisponible"
        ai_color = "#28A745" if self._ai_client.is_available else "#888888"
        self._ai_status_label = tk.Label(
            self._status_bar,
            text=ai_status,
            anchor=tk.E,
            bg="#E8E8E8",
            fg=ai_color,
            font=("Segoe UI", 9),
            padx=10,
            pady=3
        )
        self._ai_status_label.pack(side=tk.RIGHT)
        
        # Indicateur de position curseur
        self._cursor_label = tk.Label(
            self._status_bar,
            text="Ln 1, Col 1",
            anchor=tk.E,
            bg="#E8E8E8",
            fg="#555555",
            font=("Segoe UI", 9),
            padx=10,
            pady=3
        )
        self._cursor_label.pack(side=tk.RIGHT)
        
        # Lier la mise à jour de la position du curseur
        self._editor._text.bind("<KeyRelease>", self._update_cursor_position)
        self._editor._text.bind("<ButtonRelease-1>", self._update_cursor_position)
    
    def _update_cursor_position(self, event=None):
        """Met à jour l'affichage de la position du curseur."""
        try:
            position = self._editor._text.index(tk.INSERT)
            line, col = position.split(".")
            self._cursor_label.configure(text=f"Ln {line}, Col {int(col) + 1}")
        except Exception:
            pass
    
    def _set_status(self, message: str):
        """Met à jour le message de la barre de statut."""
        self._status_label.configure(text=message)

    def _build_ai_panel(self):
        """Construit la fenêtre IA (créée à la demande)."""
        self._ai_panel = AIPanel(
            None,  # Parent non utilisé - AIPanel crée sa propre fenêtre Toplevel
            self._root,
            self._ai_client
        )
        self._ai_panel.set_on_apply(self._on_ai_apply)
        self._ai_panel.set_get_editor_code(self._editor.get_code)

    def _bind_shortcuts(self):
        """Lie les raccourcis clavier globaux."""
        self._root.bind("<F5>", lambda e: self._on_run())
        self._root.bind("<Control-n>", lambda e: self._on_new_file())
        self._root.bind("<Control-N>", lambda e: self._on_new_file())
        self._root.bind("<Control-o>", lambda e: self._on_open_file())
        self._root.bind("<Control-O>", lambda e: self._on_open_file())
        self._root.bind("<Control-s>", lambda e: self._on_save_file())
        self._root.bind("<Control-S>", lambda e: self._on_save_file())
        self._root.bind("<Control-Shift-s>", lambda e: self._on_save_as())
        self._root.bind("<Control-Shift-S>", lambda e: self._on_save_as())
        self._root.bind("<Control-q>", lambda e: self._root.quit())
        self._root.bind("<Control-Q>", lambda e: self._root.quit())
        self._root.bind("<Control-e>", lambda e: self._on_show_ai_correct())
        self._root.bind("<Control-E>", lambda e: self._on_show_ai_correct())
        self._root.bind("<Control-g>", lambda e: self._on_show_ai_generate())
        self._root.bind("<Control-G>", lambda e: self._on_show_ai_generate())

    def _check_ai_availability(self):
        """Vérifie la disponibilité de l'IA au démarrage."""
        if not self._ai_client.is_available:
            self._console.log_warning(
                "Assistant IA désactivé : clé MISTRAL_API_KEY absente du fichier .env"
            )
            self._btn_ai_correct.configure(state=tk.DISABLED)
            self._btn_ai_generate.configure(state=tk.DISABLED)

    # =========================================================================
    # CALLBACKS
    # =========================================================================

    def _on_before_run(self):
        """Appelé juste avant chaque exécution de code."""
        # On peut vider la console avant chaque run si souhaité
        pass

    def _on_run(self):
        """Exécute le code de l'éditeur dans la zone preview."""
        code = self._editor.get_code()
        render_area = self._preview.get_render_area()
        
        success, message = self._executor.run(code, render_area)
        self._on_execution_result(success, message)

    def _on_execution_result(self, success: bool, message: str):
        """Traite le résultat de l'exécution."""
        if success:
            self._console.log_success(message)
        else:
            self._console.log_error(message)

    def _on_new_file(self):
        """Crée un nouveau fichier."""
        self._file_manager.new_file()
        self._editor.clear()
        self._console.clear()
        self._is_modified = False
        self._update_title()
        self._console.log_info("Nouveau fichier créé.")

    def _on_open_file(self):
        """Ouvre un fichier Python."""
        content = self._file_manager.open_file()
        if content is not None:
            self._editor.set_code(content)
            self._is_modified = False
            self._update_title()
            filename = self._file_manager.get_filename()
            self._console.log_info(f"Fichier ouvert : {filename}")

    def _on_save_file(self):
        """Sauvegarde le fichier courant."""
        content = self._editor.get_code()
        filepath = self._file_manager.save_file(content)
        if filepath:
            self._is_modified = False
            self._update_title()
            self._console.log_success(f"Fichier sauvegardé : {filepath}")

    def _on_save_as(self):
        """Sauvegarde le fichier sous un nouveau nom."""
        content = self._editor.get_code()
        filepath = self._file_manager.save_as(content)
        if filepath:
            self._is_modified = False
            self._update_title()
            self._console.log_success(f"Fichier sauvegardé : {filepath}")

    def _on_load_lesson(self, lesson_id: str):
        """Charge une leçon dans l'éditeur."""
        content = self._lesson_loader.load_lesson(lesson_id)
        if content:
            self._editor.set_code(content)
            self._is_modified = False
            self._update_title()
            
            # Trouver le nom de la leçon
            lessons = self._lesson_loader.get_lesson_list()
            lesson_name = lesson_id
            for lesson in lessons:
                if lesson["id"] == lesson_id:
                    lesson_name = lesson["name"]
                    break
            
            self._console.log_info(f"Leçon chargée : {lesson_name}")

    def _show_lesson_menu(self):
        """Affiche un menu contextuel pour choisir une leçon."""
        menu = tk.Menu(self._root, tearoff=0)
        lessons = self._lesson_loader.get_lesson_list()
        
        for lesson in lessons:
            menu.add_command(
                label=lesson["name"],
                command=lambda lid=lesson["id"]: self._on_load_lesson(lid)
            )
        
        # Positionner le menu sous le bouton
        try:
            x = self._btn_load.winfo_rootx()
            y = self._btn_load.winfo_rooty() + self._btn_load.winfo_height()
            menu.tk_popup(x, y)
        finally:
            menu.grab_release()

    def _on_reset_preview(self):
        """Réinitialise la zone de preview."""
        render_area = self._preview.get_render_area()
        for widget in render_area.winfo_children():
            widget.destroy()
        self._console.log_info("Zone de prévisualisation réinitialisée.")

    def _on_show_ai_correct(self):
        """Affiche le panneau IA en mode correction."""
        if self._ai_client.is_available:
            self._ai_panel.show("correct")

    def _on_show_ai_generate(self):
        """Affiche le panneau IA en mode génération."""
        if self._ai_client.is_available:
            self._ai_panel.show("generate")

    def _on_ai_apply(self, code: str):
        """Applique le code généré/corrigé par l'IA."""
        self._editor.set_code(code)
        self._ai_panel.hide()
        self._is_modified = True
        self._update_title()
        self._console.log_info("Code IA injecté dans l'éditeur.")

    def _on_insert_color(self, color_hex: str):
        """Insère une couleur à la position du curseur dans l'éditeur."""
        self._editor._text.insert(tk.INSERT, f'"{color_hex}"')
        self._console.log_info(f"Couleur insérée : {color_hex}")

    def _on_clear_editor(self):
        """Efface le contenu de l'éditeur."""
        self._editor.clear()
        self._is_modified = False
        self._update_title()
        self._console.log_info("Éditeur effacé.")

    def _on_console_cleared(self):
        """Appelé quand la console est effacée."""
        pass  # Pas d'action supplémentaire nécessaire

    def _on_editor_modified(self, event):
        """Appelé quand le contenu de l'éditeur est modifié."""
        # Vérifier si le flag Modified est activé
        if self._editor._text.edit_modified():
            if not self._is_modified:
                self._is_modified = True
                self._update_title()
            # Réinitialiser le flag pour les prochaines modifications
            self._editor._text.edit_modified(False)

    def _update_title(self):
        """Met à jour le titre de la fenêtre."""
        filename = self._file_manager.get_filename()
        if filename:
            display_name = truncate_text(filename, 40)
        else:
            display_name = "Sans titre"
        
        modified_marker = " *" if self._is_modified else ""
        
        self._root.title(
            f"{APP_TITLE} v{APP_VERSION} — {display_name}{modified_marker}"
        )

    def run(self):
        """Lance la boucle principale de l'application."""
        self._root.mainloop()


# =============================================================================
# POINT D'ENTRÉE
# =============================================================================
if __name__ == "__main__":
    app = TkLearnApp()
    app.run()
