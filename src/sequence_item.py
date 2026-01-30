# Commande COMPLÈTE - Copiez-collez tout le bloc
"""
Classe SequenceItem pour représenter une séquence biologique
"""

from Bio.Seq import Seq

class SequenceItem:
    def __init__(self, seq_id, description, sequence):
        self._id = seq_id
        self._description = description
        self._sequence = Seq(sequence.upper())
    
    @property
    def id(self):
        return self._id
    
    @property
    def description(self):
        return self._description
    
    @property
    def sequence(self):
        return self._sequence
    
    def length(self):
        return len(self._sequence)
    
    def gc_content(self):
        seq_str = str(self._sequence).upper()
        gc_count = seq_str.count('G') + seq_str.count('C')
        total = len(seq_str)
        return (gc_count / total) * 100 if total > 0 else 0.0
    
    def reverse_complement(self):
        return self._sequence.reverse_complement()
    
    def is_valid_dna(self):
        valid_chars = set("ACGTN")
        seq_chars = set(str(self._sequence).upper())
        return seq_chars.issubset(valid_chars)
    
    def __str__(self):
        return f"SequenceItem({self._id}, length={self.length()})"

def test_sequence_item():
    print("=== TEST SequenceItem ===")
    seq = SequenceItem("test_seq", "Séquence test", "ATGCTAGCTAGCTAGCTAGC")
    print(f"ID: {seq.id}")
    print(f"Longueur: {seq.length()}")
    print(f"%GC: {seq.gc_content():.2f}%")
    print(f"Valide: {seq.is_valid_dna()}")

if __name__ == "__main__":
    test_sequence_item()

