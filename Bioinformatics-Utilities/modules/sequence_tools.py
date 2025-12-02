def is_nucleic_acid(seq: str) -> bool:
    """
    Checks if the sequence is a nucleic acid (DNA or RNA).

    Args:
        seq (str): The nucleotide sequence.

    Returns:
        bool: True if sequence contains only DNA or RNA nucleotides, False otherwise.
    """
    seq_upper = seq.upper()
    allowed_dna = set("ATCG")
    allowed_rna = set("AUCG")

    set_seq = set(seq_upper)
    if not set_seq:  # Empty sequence
        return False
    if "T" in set_seq and "U" in set_seq:  # T and U in the same sequence
        return False
    if set_seq.issubset(allowed_dna):  # DNA
        return True
    if set_seq.issubset(allowed_rna):  # RNA
        return True
    return False


def transcribe(seq: str) -> str:
    """
    Transcribes DNA sequence into RNA by replacing all 'T' with 'U'.

    Args:
        seq (str): DNA sequence.

    Returns:
        str: RNA sequence. If input already contains 'U', returns input unchanged.
    """
    seq_upper = seq.upper()
    if "U" in seq_upper:  # Transcription in RNA is not needed (return seq)
        return seq
    result_chars = []
    for ch in seq:  # Replaces T with U while preserving the case
        if ch == "T":
            result_chars.append("U")
        elif ch == "t":
            result_chars.append("u")
        else:
            result_chars.append(ch)
    return "".join(result_chars)


def reverse(seq: str) -> str:
    """
    Returns the reversed sequence.

    Args:
        seq (str): Input nucleotide sequence.

    Returns:
        str: Reversed sequence.
    """
    return seq[::-1]


def complement(seq: str) -> str:
    """
    Returns the complement of a DNA or RNA sequence.

    Args:
        seq (str): Input nucleotide sequence.

    Returns:
        str: Complement sequence.
    """
    comp_map_dna = {
        "A": "T",
        "T": "A",
        "C": "G",
        "G": "C",
        "a": "t",
        "t": "a",
        "c": "g",
        "g": "c",
    }
    comp_map_rna = {
        "A": "U",
        "U": "A",
        "C": "G",
        "G": "C",
        "a": "u",
        "u": "a",
        "c": "g",
        "g": "c",
    }

    seq_upper = seq.upper()
    if "U" in seq_upper:
        comp_map = comp_map_rna
    else:
        comp_map = comp_map_dna

    result_chars = []
    for ch in seq:
        result_chars.append(comp_map.get(ch, ch))
    return "".join(result_chars)


def reverse_complement(seq: str) -> str:
    """
    Returns the reverse complement of a DNA or RNA sequence.

    Args:
        seq (str): Input nucleotide sequence.

    Returns:
        str: Reverse complement sequence.
    """
    return reverse(complement(seq))
