def proteins(strand):
    # Dictionary for codon translation
    codons_map = {
        "AUG": "Methionine",
        "UUU": "Phenylalanine", "UUC": "Phenylalanine",
        "UUA": "Leucine", "UUG": "Leucine",
        "UCU": "Serine", "UCC": "Serine", "UCA": "Serine", "UCG": "Serine",
        "UAU": "Tyrosine", "UAC": "Tyrosine",
        "UGU": "Cysteine", "UGC": "Cysteine",
        "UGG": "Tryptophan",
        "UAA": "STOP", "UAG": "STOP", "UGA": "STOP"
    }

    result = []
    
    # Process the strand in 3-character steps
    for i in range(0, len(strand), 3):
        codon = strand[i:i+3]

        # Check for incomplete codons
        if len(codon) < 3:
            raise ValueError("Invalid codon")

        # Check if the codon exists in the map
        if codon not in codons_map:
            raise ValueError("Invalid codon")

        protein = codons_map[codon]

        # Stop translation if a STOP codon is found
        if protein == "STOP":
            break
            
        result.append(protein)

    # Ensure the list is returned to the test suite
    return result