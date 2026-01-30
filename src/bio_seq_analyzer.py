# Commande COMPLÈTE - Copiez-collez tout

"""
BioSeq Analyzer - Version simple et fonctionnelle
"""

import os
import sys

# Ajouter le dossier courant au path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

print("=" * 60)
print("BIOSEQ ANALYZER - MINI PROJET BIOPYTHON")
print("=" * 60)

# Test de Biopython
try:
    from Bio import SeqIO
    from Bio.Seq import Seq
    print("✅ Biopython importé avec succès")
except ImportError:
    print("❌ Biopython non installé")
    print("Installez avec: pip install biopython")
    sys.exit(1)

# Test de nos modules
try:
    from sequence_item import SequenceItem
    from sequence_dataset import SequenceDataset
    from fasta_utils import read_fasta_file, display_sequence_info
    print("✅ Modules du projet importés")
except ImportError as e:
    print(f"❌ Erreur d'importation: {e}")
    sys.exit(1)

def main():
    print("\n=== DÉBUT DE L'ANALYSE ===")
    
    # 1. Créer un fichier example.fasta s'il n'existe pas
    fasta_file = os.path.join("..", "data", "example.fasta")
    if not os.path.exists(fasta_file):
        print(f"\nCréation de {fasta_file}...")
        os.makedirs(os.path.dirname(fasta_file), exist_ok=True)
        
        with open(fasta_file, "w") as f:
            f.write(""">seq1 Homo_sapiens_COI
ATGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGC
TAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGC
>seq2 Mus_musculus_COI
ATGCTAGCTGGCTAGATAGCTAGCTTCATAGCTAGCTAGCTAGCTAGCTAGC
TAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGC
>seq3 Rattus_norvegicus_COI
ATGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGC
GGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGC""")
        
        print(f"✅ Fichier créé avec 3 séquences")
    
    # 2. Lire le fichier FASTA
    print(f"\nLecture du fichier: {fasta_file}")
    records = read_fasta_file(fasta_file)
    
    if not records:
        print("Aucune séquence trouvée")
        return
    
    # 3. Afficher les informations
    display_sequence_info(records)
    
    # 4. Utiliser SequenceItem
    print("\n=== TEST SEQUENCEITEM ===")
    if records:
        seq_item = SequenceItem(
            records[0].id,
            records[0].description,
            str(records[0].seq)
        )
        
        print(f"ID: {seq_item.id}")
        print(f"Longueur: {seq_item.length()}")
        print(f"%GC: {seq_item.gc_content():.2f}%")
        print(f"Complément inverse (50 premiers): {str(seq_item.reverse_complement())[:50]}")
        print(f"ADN valide: {seq_item.is_valid_dna()}")
    
    # 5. Utiliser SequenceDataset
    print("\n=== TEST SEQUENCEDATASET ===")
    dataset = SequenceDataset()
    
    # Ajouter toutes les séquences
    for record in records:
        item = SequenceItem(record.id, record.description, str(record.seq))
        dataset.add_sequence(item)
    
    print(f"Dataset contient {len(dataset.items)} séquences")
    
    longest = dataset.longest_sequence()
    if longest:
        print(f"Séquence la plus longue: {longest.id} ({longest.length()} bp)")
    
    print(f"%GC moyen du dataset: {dataset.average_gc_content():.2f}%")
    
    print("\n" + "=" * 60)
    print("✅ ANALYSE TERMINÉE AVEC SUCCÈS!")
    print("=" * 60)

if __name__ == "__main__":
    main()

