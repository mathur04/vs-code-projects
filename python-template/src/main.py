"""Point d'entrée du projet."""

import numpy as np


def main() -> None:
    """Fonction principale — à remplacer."""
    rng = np.random.default_rng(seed=42)
    echantillon = rng.normal(loc=0.0, scale=1.0, size=1000)
    print(f"Moyenne empirique : {echantillon.mean():.4f}")
    print(f"Écart-type empirique : {echantillon.std(ddof=1):.4f}")


if __name__ == "__main__":
    main()
