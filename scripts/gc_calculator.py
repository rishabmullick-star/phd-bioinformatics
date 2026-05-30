from Bio.Seq import Seq

# Define some DNA sequences
sequences = {
    "Gene_A": "ATGCGCGCGCGTATATATATATAT",
    "Gene_B": "ATGATGATGATGATGATGATGATG",
    "Gene_C": "GCGCGCGCGCGCGCGCGCGCGCGC"
}

# Calculate GC content for each
for name, seq in sequences.items():
    dna = Seq(seq)
    length = len(dna)
    gc = (dna.count("G") + dna.count("C")) / length * 100
    print(f"{name}: Length={length}, GC%={gc:.1f}%")
