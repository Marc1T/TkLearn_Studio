"""
Fonctions utilitaires sans dépendance vers les autres modules du projet.
"""

import os
import re
from datetime import datetime
from pathlib import Path


def load_icon(filename: str, size: int = 16):
    """
    Charge une icône PNG ou SVG depuis assets/icons/.
    
    Args:
        filename: Nom du fichier (ex: "run.png" ou "run.svg")
        size: Taille souhaitée en pixels (utilisé pour SVG)
    
    Returns:
        ImageTk.PhotoImage si le fichier existe, None sinon.
        Dégradation gracieuse obligatoire : jamais d'exception.
    """
    try:
        # Import tardif pour éviter la dépendance au niveau module
        import tkinter as tk
        
        # Chemin relatif depuis la racine du projet
        base_path = Path(__file__).parent.parent.parent
        icon_path = base_path / "assets" / "icons" / filename
        
        # Chercher aussi la version SVG si PNG demandé mais inexistant
        if not icon_path.exists() and filename.endswith(".png"):
            svg_name = filename.replace(".png", ".svg")
            svg_path = base_path / "assets" / "icons" / svg_name
            if svg_path.exists():
                icon_path = svg_path
        
        if not icon_path.exists():
            return None
        
        # Gestion SVG avec svglib + reportlab + Pillow
        if str(icon_path).lower().endswith(".svg"):
            try:
                import io
                from svglib.svglib import svg2rlg
                from reportlab.graphics import renderPM
                from PIL import Image, ImageTk
                
                # Charger le SVG
                drawing = svg2rlg(str(icon_path))
                if drawing is None:
                    return None
                
                # Calculer le facteur d'échelle
                scale_x = size / drawing.width if drawing.width else 1
                scale_y = size / drawing.height if drawing.height else 1
                scale = min(scale_x, scale_y)
                
                drawing.width = size
                drawing.height = size
                drawing.scale(scale, scale)
                
                # Convertir en PNG en mémoire
                png_data = renderPM.drawToString(drawing, fmt="PNG")
                image = Image.open(io.BytesIO(png_data))
                
                # Redimensionner si nécessaire
                image = image.resize((size, size), Image.Resampling.LANCZOS)
                return ImageTk.PhotoImage(image)
            except ImportError:
                # svglib ou reportlab non installé
                return None
            except Exception:
                return None
        
        # Gestion PNG native ou avec Pillow pour le redimensionnement
        try:
            from PIL import Image, ImageTk
            image = Image.open(str(icon_path))
            image = image.resize((size, size), Image.Resampling.LANCZOS)
            return ImageTk.PhotoImage(image)
        except ImportError:
            # Pillow non installé, utiliser PhotoImage basique
            return tk.PhotoImage(file=str(icon_path))
    
    except Exception:
        return None


def clean_json_response(raw_response: str) -> str:
    """
    Nettoie une réponse LLM contenant potentiellement du JSON enveloppé
    dans des balises markdown.
    
    Args:
        raw_response: Texte brut de la réponse LLM
    
    Returns:
        Chaîne nettoyée prête pour json.loads()
    """
    if not raw_response:
        return ""
    
    text = raw_response.strip()
    
    # Pattern pour blocs de code markdown : ```json ... ``` ou ``` ... ```
    # Gère les variantes : ```json, ```JSON, ```python, ou juste ```
    pattern = r"```(?:json|JSON|python|PYTHON)?\s*\n?(.*?)\n?```"
    
    match = re.search(pattern, text, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()
    
    # Si pas de bloc markdown, retourner le texte tel quel
    return text


def format_timestamp() -> str:
    """
    Retourne l'heure courante au format [HH:MM:SS].
    
    Returns:
        Chaîne formatée pour horodatage console
    """
    return datetime.now().strftime("[%H:%M:%S]")


def truncate_text(text: str, max_length: int = 50) -> str:
    """
    Tronque un texte avec ellipse si nécessaire.
    
    Args:
        text: Texte à tronquer
        max_length: Longueur maximale (défaut: 50)
    
    Returns:
        Texte tronqué avec "..." si dépassement
    """
    if not text:
        return ""
    
    if len(text) <= max_length:
        return text
    
    return text[:max_length - 3] + "..."


class ToolTip:
    """
    Tooltip élégant pour les widgets Tkinter.
    Affiche un texte d'aide au survol d'un widget.
    """
    
    def __init__(self, widget, text: str, delay: int = 400):
        """
        Crée un tooltip pour un widget.
        
        Args:
            widget: Widget Tkinter auquel attacher le tooltip
            text: Texte à afficher
            delay: Délai avant affichage en ms (défaut: 400)
        """
        self.widget = widget
        self.text = text
        self.delay = delay
        self.tooltip_window = None
        self.schedule_id = None
        
        widget.bind("<Enter>", self._on_enter)
        widget.bind("<Leave>", self._on_leave)
        widget.bind("<ButtonPress>", self._on_leave)
    
    def _on_enter(self, event=None):
        """Planifie l'affichage du tooltip."""
        self._cancel_schedule()
        self.schedule_id = self.widget.after(self.delay, self._show_tooltip)
    
    def _on_leave(self, event=None):
        """Cache le tooltip et annule la planification."""
        self._cancel_schedule()
        self._hide_tooltip()
    
    def _cancel_schedule(self):
        """Annule l'affichage planifié."""
        if self.schedule_id:
            self.widget.after_cancel(self.schedule_id)
            self.schedule_id = None
    
    def _show_tooltip(self):
        """Affiche le tooltip."""
        if self.tooltip_window:
            return
        
        # Position du tooltip
        x = self.widget.winfo_rootx() + self.widget.winfo_width() // 2
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 5
        
        # Créer la fenêtre tooltip
        import tkinter as tk
        self.tooltip_window = tk.Toplevel(self.widget)
        self.tooltip_window.wm_overrideredirect(True)
        self.tooltip_window.wm_geometry(f"+{x}+{y}")
        
        # Style du tooltip
        label = tk.Label(
            self.tooltip_window,
            text=self.text,
            background="#333333",
            foreground="#FFFFFF",
            relief="flat",
            borderwidth=0,
            font=("Segoe UI", 9),
            padx=8,
            pady=4
        )
        label.pack()
        
        # Ajuster la position pour centrer sous le widget
        self.tooltip_window.update_idletasks()
        tooltip_width = self.tooltip_window.winfo_width()
        x = self.widget.winfo_rootx() + (self.widget.winfo_width() - tooltip_width) // 2
        self.tooltip_window.wm_geometry(f"+{x}+{y}")
    
    def _hide_tooltip(self):
        """Cache le tooltip."""
        if self.tooltip_window:
            self.tooltip_window.destroy()
            self.tooltip_window = None


def create_tooltip(widget, text: str) -> ToolTip:
    """
    Crée un tooltip pour un widget (fonction utilitaire).
    
    Args:
        widget: Widget Tkinter
        text: Texte d'aide à afficher
    
    Returns:
        Instance ToolTip créée
    """
    return ToolTip(widget, text)
