# These tests are auto-generated with test data from:
# https://github.com/exercism/problem-specifications/tree/main/exercises/protein-translation/canonical-data.json
# File last updated on 2026-04-11

import pytest
from protein_translation import proteins

# We use parametrize to handle all standard translation cases in one clean block
@pytest.mark.parametrize("value, expected", [
    ("AUG", ["Methionine"]),
    ("UUU", ["Phenylalanine"]),
    ("UUC", ["Phenylalanine"]),
    ("UUA", ["Leucine"]),
    ("UUG", ["Leucine"]),
    ("UCU", ["Serine"]),
    ("UCC", ["Serine"]),
    ("UCA", ["Serine"]),
    ("UCG", ["Serine"]),
    ("UAU", ["Tyrosine"]),
    ("UAC", ["Tyrosine"]),
    ("UGU", ["Cysteine"]),
    ("UGC", ["Cysteine"]),
    ("UGG", ["Tryptophan"]),
    ("UAA", []),
    ("UAG", []),
    ("UGA", []),
    ("UUUUUU", ["Phenylalanine", "Phenylalanine"]),
    ("UUAUUG", ["Leucine", "Leucine"]),
    ("AUGUUUUGG", ["Methionine", "Phenylalanine", "Tryptophan"]),
    ("UAGUGG", []),
    ("UGGUAG", ["Tryptophan"]),
    ("AUGUUUUAA", ["Methionine", "Phenylalanine"]),
    ("UGGUAGUGG", ["Tryptophan"]),
    ("UGGUGUUAUUAAUGGUUU", ["Tryptophan", "Cysteine", "Tyrosine"]),
    ("AUGAUG", ["Methionine", "Methionine"]),
])
def test_proteins_translation(value, expected):
    # Using simple assert for cleaner output
    assert proteins(value) == expected


# Separate block for error handling cases (The "Complicated" part)
@pytest.mark.parametrize("invalid_value", [
    ("AAA"),   # Non-existing codon
    ("AUGU"),  # Incomplete sequence
])
def test_proteins_raises_error_on_invalid_input(invalid_value):
    with pytest.raises(ValueError, match="Invalid codon"):
        proteins(invalid_value)