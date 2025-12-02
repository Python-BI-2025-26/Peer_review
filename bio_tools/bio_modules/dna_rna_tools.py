# bio_modules/dna_rna_tools.py

"""
DNA/RNA tools module
Includes:
- DNA check
- RNA check
- Nucleic acid check
- Transcribe
- Reverse
- Complement
- Reverse complement
"""


def is_dna(seq: str) -> bool:
    """Check if sequence is valid DNA"""
    return set(seq.upper()).issubset({"A", "T", "C", "G"})


def is_rna(seq: str) -> bool:
    """Check if sequence is valid RNA"""
    return set(seq.upper()).issubset({"A", "U", "C", "G"})


def is_nucleic_acid(seq: str) -> bool:
    """Check if sequence is valid DNA or RNA"""
    return is_dna(seq) or is_rna(seq)


def transcribe(seq: str) -> str:
    """Transcribe DNA sequence to RNA"""
    if not is_dna(seq):
        raise ValueError(f"Transcription requires DNA, got: {seq}")
    return seq.upper().replace("T", "U").replace("t", "u")


def reverse(seq: str) -> str:
    """Return reversed sequence"""
    return seq[::-1]


def complement(seq: str) -> str:
    # For RNA input, returns cDNA (not complementary RNA sequence)
    """Return complement of a DNA or RNA sequence"""
    if not is_nucleic_acid(seq):
        raise ValueError(f"Invalid nucleic acid sequence: {seq}")

    complement_map = {
        "A": "T",
        "T": "A",
        "G": "C",
        "C": "G",
        "a": "t",
        "t": "a",
        "g": "c",
        "c": "g",
        "U": "A",
        "u": "a",
    }

    return "".join(complement_map.get(base, base) for base in seq)


def reverse_complement(seq: str) -> str:
    """Return reverse complement of sequence"""
    return reverse(complement(seq))


def run_dna_rna_tools(*args: str) -> str | list[str] | bool:
    """
    Execute DNA/RNA utility operation on one or more sequences.

    Last argument is the operation name.
    Supported operations:
    - is_nucleic_acid
    - transcribe
    - reverse
    - complement
    - reverse_complement
    """
    if len(args) < 2:
        raise ValueError("At least one sequence and one operation required")

    *sequences, operation = args

    operations = {
        "is_nucleic_acid": is_nucleic_acid,
        "transcribe": transcribe,
        "reverse": reverse,
        "complement": complement,
        "reverse_complement": reverse_complement,
    }

    if operation not in operations:
        raise ValueError(f"Unknown operation: {operation}")

    func = operations[operation]

    results = [func(seq) for seq in sequences]

    return results[0] if len(results) == 1 else results
