"""
Fonctions utilitaires pour la manipulation de fichiers FASTA
"""

from Bio import SeqIO

def read_fasta_file(filepath):
    try:
        records = list(SeqIO.parse(filepath, "fasta"))
        print(f"✓ {len(records)} séquence(s) lue(s) depuis '{filepath}'")
        return records
    except FileNotFoundError:
        print(f"✗ Fichier '{filepath}' non trouvé")
        return []
    except Exception as e:
        print(f"✗ Erreur: {e}")
        return []

def display_sequence_info(records):
    if not records:
        print("Aucune séquence à afficher")
        return
    
    print("\n=== INFORMATIONS DES SÉQUENCES ===")
    for i, record in enumerate(records, 1):
        print(f"\nSéquence {i}:")
        print(f"  ID: {record.id}")
        try:
            seq_str = str(record.seq).upper()
        except UnicodeDecodeError:
            # Si on ne peut pas décoder en ASCII, on essaie en latin-1
            try:
                seq_str = record.seq._data.decode('latin-1').upper()
            except:
                print(f"  Impossible de décoder la séquence. Longueur brute: {len(record.seq)}")
                continue
        
        print(f"  Longueur: {len(seq_str)} nucléotides")
        if seq_str:
            gc_count = seq_str.count('G') + seq_str.count('C')
            gc_percent = (gc_count / len(seq_str)) * 100
            print(f"  %GC: {gc_percent:.2f}%")

def validate_dna_sequence(sequence, min_length=100):
    seq_clean = sequence.upper().replace(" ", "").replace("\n", "")
    
    if len(seq_clean) < min_length:
        return False, f"Trop court ({len(seq_clean)} < {min_length})"
    
    valid_chars = set("ACGTN")
    invalid_chars = set(seq_clean) - valid_chars
    if invalid_chars:
        return False, f"Caractères invalides: {', '.join(invalid_chars)}"
    
    return True, "Séquence valide"

def calculate_sequence_statistics(record):
    try:
        sequence = str(record.seq).upper()
    except UnicodeDecodeError:
        # Fallback to latin-1
        sequence = record.seq._data.decode('latin-1').upper()
    
    length = len(sequence)
    
    counts = {
        'A': sequence.count('A'),
        'C': sequence.count('C'),
        'G': sequence.count('G'),
        'T': sequence.count('T'),
        'N': sequence.count('N'),
        'total': length
    }
    
    if length > 0:
        gc_percent = ((counts['G'] + counts['C']) / length) * 100
    else:
        gc_percent = 0.0
    
    return {
        'id': record.id,
        'length': length,
        'counts': counts,
        'gc_percent': gc_percent
    }

def test_fasta_utils():
    print("=== TEST fasta_utils ===")
    
    # Créer un fichier test
    test_content = """>seq1 Test sequence
ATGCTAGCTAGCTAGCTAGCTAGC
>seq2 Another test
ATGCTAGCTGGCTAGATAGCTAGC"""
    
    with open("test.fasta", "w") as f:
        f.write(test_content)
    
    # Test lecture
    records = read_fasta_file("test.fasta")
    
    if records:
        # Test affichage
        display_sequence_info(records)
        
        # Test validation
        print("\n=== VALIDATION ===")
        for record in records:
            is_valid, message = validate_dna_sequence(str(record.seq), min_length=20)
            print(f"{record.id}: {message}")
        
        # Test statistiques
        print("\n=== STATISTIQUES ===")
        for record in records:
            stats = calculate_sequence_statistics(record)
            print(f"{stats['id']}: {stats['length']} bp, GC: {stats['gc_percent']:.1f}%")
    
    # Nettoyer
    import os
    if os.path.exists("test.fasta"):
        os.remove("test.fasta")

if __name__ == "__main__":
    test_fasta_utils()
