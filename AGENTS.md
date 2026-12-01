# Conventions du dépôt

- Code Python 3.12 dans `src/durations/`, tests pytest dans `tests/`.
- Lancer les tests : `uv run --frozen pytest`.
- Les fonctions publiques ont une docstring en français qui décrit leur contrat ; un écart entre la docstring et le comportement est un bug.
- Les erreurs d'entrée lèvent `ValueError` avec un message explicite.
- Pas de dépendance d'exécution.
