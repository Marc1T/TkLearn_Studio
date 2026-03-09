"""
Constantes globales de TkLearn Studio.
Aucune valeur magique ne doit apparaître ailleurs dans le code.
"""

# =============================================================================
# IDENTITÉ DE L'APPLICATION
# =============================================================================
APP_TITLE = "TkLearn Studio"
APP_VERSION = "1.0.0"
WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 850
WINDOW_MIN_WIDTH = 1000
WINDOW_MIN_HEIGHT = 600

# =============================================================================
# POLICES
# =============================================================================
FONT_MONO = ("Consolas", 12)
FONT_MONO_CONSOLE = ("Consolas", 11)
FONT_UI = ("Segoe UI", 10)
FONT_UI_BOLD = ("Segoe UI", 10, "bold")

# =============================================================================
# PALETTE DE COULEURS
# =============================================================================
COLOR_BG_MAIN = "#F5F5F5"           # Fond général (gris très clair)
COLOR_BG_EDITOR = "#1E1E1E"         # Fond éditeur (sombre, style VS Code)
COLOR_FG_EDITOR = "#D4D4D4"         # Texte éditeur (clair)
COLOR_BG_CONSOLE = "#0C0C0C"        # Fond console (très sombre)
COLOR_FG_CONSOLE = "#CCCCCC"        # Texte console (clair)
COLOR_BG_PREVIEW = "#FFFFFF"        # Fond prévisualisation (blanc pur)
COLOR_BG_TOOLBAR = "#FFFFFF"        # Fond toolbar (blanc)
COLOR_ACCENT = "#0078D4"            # Accentuation principale (bleu)
COLOR_ACCENT_HOVER = "#005A9E"      # Accentuation survol (bleu sombre)
COLOR_SUCCESS = "#28A745"           # Succès (vert)
COLOR_ERROR = "#DC3545"             # Erreur (rouge)
COLOR_WARNING = "#FFC107"           # Avertissement (jaune ambré)
COLOR_INFO = "#17A2B8"              # Info (bleu clair)
COLOR_BORDER = "#E0E0E0"            # Bordure (gris clair)
COLOR_BG_AI_PANEL = "#E3F2FD"       # Fond panneau IA (bleu très clair)

# =============================================================================
# COLORATION SYNTAXIQUE (pour fond sombre)
# =============================================================================
SYNTAX = {
    "keyword": "#569CD6",    # Bleu clair (if, def, class, etc.)
    "string": "#CE9178",     # Orange doux (chaînes de caractères)
    "comment": "#6A9955",    # Vert olive (commentaires)
    "builtin": "#DCDCAA",    # Jaune pâle (fonctions intégrées)
    "number": "#B5CEA8",     # Vert clair (nombres)
    "operator": "#D4D4D4",   # Gris clair (opérateurs)
}

# =============================================================================
# MOTS-CLÉS PYTHON
# =============================================================================
KEYWORDS = [
    "False", "None", "True", "and", "as", "assert", "async", "await",
    "break", "class", "continue", "def", "del", "elif", "else", "except",
    "finally", "for", "from", "global", "if", "import", "in", "is",
    "lambda", "nonlocal", "not", "or", "pass", "raise", "return", "try",
    "while", "with", "yield",
]

# =============================================================================
# BUILTINS COURANTS
# =============================================================================
BUILTINS = [
    "abs", "all", "any", "bin", "bool", "chr", "dict", "dir", "enumerate",
    "eval", "exec", "filter", "float", "format", "getattr", "hasattr", "hex",
    "id", "input", "int", "isinstance", "issubclass", "iter", "len", "list",
    "map", "max", "min", "next", "object", "open", "ord", "pow", "print",
    "property", "range", "repr", "reversed", "round", "set", "setattr",
    "slice", "sorted", "str", "sum", "super", "tuple", "type", "vars", "zip",
]

# =============================================================================
# CONFIGURATION MISTRAL
# =============================================================================
MISTRAL_MODEL = "mistral-small-latest"
MISTRAL_TIMEOUT = 30  # secondes

# =============================================================================
# CONFIGURATION CONSOLE
# =============================================================================
CONSOLE_MAX_LINES = 500
CONSOLE_TIMESTAMP_ENABLED = True
