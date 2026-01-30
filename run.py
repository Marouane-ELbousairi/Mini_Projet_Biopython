# Commande COMPLÈTE - Copiez-collez tout

# !/usr/bin/env python3


"""
Fichier d'exécution depuis la racine du projet
"""

import os
import sys

# Ajouter src au path
src_path = os.path.join(os.path.dirname(__file__), "src")
sys.path.insert(0, src_path)

print("=" * 60)
print("LANCEMENT DU PROJET BIOPYTHON")
print("=" * 60)

try:
    # Importer et exécuter le programme principal
    from bio_seq_analyzer import main

    main()

except ImportError as e:
    print(f"❌ Erreur d'importation: {e}")
    print("\nVérifiez que:")
    print("1. Vous êtes dans le dossier Mini_Projet_Biopython")
    print("2. Les fichiers sont dans src/")
    print("3. Biopython est installé: pip install biopython")

    # Liste les fichiers
    print("\nFichiers dans src/:")
    src_dir = os.path.join(os.path.dirname(__file__), "src")
    if os.path.exists(src_dir):
        for file in os.listdir(src_dir):
            print(f"  - {file}")
    else:
        print("  Dossier src/ non trouvé!")

print("\n" + "=" * 60)
