"""
Client pour l'API Mistral AI.
Module Core pur : aucun widget Tkinter.
"""

import json
import os

from dotenv import load_dotenv

from src.utils.constants import MISTRAL_MODEL, MISTRAL_TIMEOUT
from src.utils.helpers import clean_json_response


class MistralClient:
    """
    Communique avec l'API Mistral pour la correction et génération de code.
    Gère gracieusement l'absence de clé API.
    """

    def __init__(self):
        """
        Initialise le client Mistral.
        Ne lève jamais d'exception.
        """
        self._client = None
        self.is_available = False
        self._error_message = None

        # Charger les variables d'environnement
        load_dotenv()

        api_key = os.getenv("MISTRAL_API_KEY")

        if not api_key:
            self._error_message = "Clé MISTRAL_API_KEY absente du fichier .env"
            return

        try:
            from mistralai import Mistral
            self._client = Mistral(api_key=api_key)
            self.is_available = True
        except Exception as e:
            self._error_message = f"Erreur d'initialisation Mistral : {str(e)}"

    def get_error_message(self) -> str:
        """Retourne le message d'erreur d'initialisation si disponible."""
        return self._error_message

    def correct_code(self, code: str) -> dict:
        """
        Demande à Mistral de corriger le code Python/Tkinter.
        
        Args:
            code: Code Python à corriger
        
        Returns:
            Dictionnaire avec corrected_code, corrections, has_errors
            ou avec error en cas de problème
        """
        if not self.is_available:
            return {"error": self._error_message or "Client Mistral non disponible"}

        system_prompt = """Tu es un expert Python/Tkinter.
Analyse le code fourni et identifie :
- Les erreurs de syntaxe Python
- Les erreurs d'utilisation de l'API Tkinter
- Les mauvaises pratiques

Fournis le code corrigé complet et explique chaque correction.

IMPORTANT : Le code s'exécute dans un namespace où 'root' est un tk.Frame déjà créé.
Ne jamais ajouter tk.Tk() ni mainloop().

Réponds UNIQUEMENT en JSON avec cette structure exacte :
{
    "corrected_code": "le code corrigé complet",
    "corrections": ["description de correction 1", "description de correction 2"],
    "has_errors": true ou false selon si des erreurs ont été trouvées
}"""

        user_prompt = f"Voici le code à analyser et corriger :\n\n```python\n{code}\n```"

        return self._call_api(system_prompt, user_prompt)

    def generate_code(self, description: str) -> dict:
        """
        Demande à Mistral de générer du code Python/Tkinter.
        
        Args:
            description: Description en langage naturel
        
        Returns:
            Dictionnaire avec generated_code, description
            ou avec error en cas de problème
        """
        if not self.is_available:
            return {"error": self._error_message or "Client Mistral non disponible"}

        system_prompt = """Tu es un expert Python/Tkinter.
Génère du code Python/Tkinter fonctionnel correspondant à la description.

CONTRAINTES OBLIGATOIRES :
- Le code s'exécute dans un namespace où 'root' est un tk.Frame déjà créé
- Ne JAMAIS créer de fenêtre tk.Tk()
- Ne JAMAIS appeler mainloop()
- Utiliser uniquement tkinter (tk) et tkinter.ttk (ttk)
- Commenter chaque section significative du code

Réponds UNIQUEMENT en JSON avec cette structure exacte :
{
    "generated_code": "le code Python complet et fonctionnel",
    "description": "brève description de ce qui a été généré"
}"""

        user_prompt = f"Génère du code Tkinter pour : {description}"

        return self._call_api(system_prompt, user_prompt)

    def _call_api(self, system_prompt: str, user_prompt: str) -> dict:
        """
        Effectue l'appel API Mistral.
        
        Args:
            system_prompt: Instructions système
            user_prompt: Message utilisateur
        
        Returns:
            Dictionnaire parsé ou erreur
        """
        try:
            response = self._client.chat.complete(
                model=MISTRAL_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                timeout_ms=MISTRAL_TIMEOUT * 1000
            )

            # Extraire le contenu de la réponse
            raw_content = response.choices[0].message.content

            # Nettoyer les éventuels blocs markdown
            cleaned_content = clean_json_response(raw_content)

            # Parser le JSON
            result = json.loads(cleaned_content)
            return result

        except json.JSONDecodeError as e:
            return {"error": f"Réponse JSON invalide : {str(e)}"}
        except TimeoutError:
            return {"error": "Délai d'attente dépassé pour l'API Mistral"}
        except Exception as e:
            return {"error": f"Erreur API Mistral : {str(e)}"}

