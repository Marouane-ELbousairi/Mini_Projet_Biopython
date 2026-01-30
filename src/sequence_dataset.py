# Commande COMPLÈTE - Copiez-collez tout
"""
Classe SequenceDataset pour gérer une collection de séquences
"""

from Bio import SeqIO
from sequence_item import SequenceItem

class SequenceDataset:
    def __init__(self):
        self._items = []
    
    @property
    def items(self):
        return self._items
    
    def add_sequence(self, item):
        self._items.append(item)
    
    def load_from_fasta(self, filepath):
        try:
            records = list(SeqIO.parse(filepath, "fasta"))
            print(f"Chargement de {filepath}: {len(records)} séquences")
            
            for record in records:
                seq_item = SequenceItem(
                    record.id,
                    record.description,
                    str(record.seq)
                )
                self.add_sequence(seq_item)
            
            print(f"✓ {len(records)} séquences chargées")
            
        except FileNotFoundError:
            print(f"✗ Fichier '{filepath}' non trouvé")
        except Exception as e:
            print(f"✗ Erreur: {e}")
    
    def longest_sequence(self):
        if not self._items:
            return None
        return max(self._items, key=lambda x: x.length())
    
    def average_gc_content(self):
        if not self._items:
            return 0.0
        total_gc = sum(item.gc_content() for item in self._items)
        return total_gc / len(self._items)

def test_sequence_dataset():
    print("=== TEST SequenceDataset ===")
    dataset = SequenceDataset()
    
    seq1 = SequenceItem("seq1", "Test 1", "ATGCTAGCTAGCTAGCTAGC" * 10)
    seq2 = SequenceItem("seq2", "Test 2", "ATGCTAGCTAGCTAGCTAGC" * 5)
    
    dataset.add_sequence(seq1)
    dataset.add_sequence(seq2)
    
    print(f"Nombre de séquences: {len(dataset.items)}")
    
    longest = dataset.longest_sequence()
    if longest:
        print(f"Plus longue: {longest.id} ({longest.length()} bp)")
    
    print(f"%GC moyen: {dataset.average_gc_content():.2f}%")

if __name__ == "__main__":
    test_sequence_dataset()

