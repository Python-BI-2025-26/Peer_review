#main.py
def run_dna_rna_tools(*args):

    if len(args) < 2:
        raise ValueError("At least one sequence and one operation required")

    sequences = args[:-1]
    operation = args[-1]

    valid_operations = {
        "is_nucleic_acid",
        "transcribe",
        "reverse",
        "complement",
        "reverse_complement",
    }
    if operation not in valid_operations:
        raise ValueError(f"Unknown operation: {operation}")

    if operation == "is_nucleic_acid":
        results = []
        for seq in sequences:
            valid_chars = all(base.upper() in {"A", "T", "G", "C", "U"} for base in seq)
            if not valid_chars:
                results.append(False)
                continue

            has_t = any(base.upper() == "T" for base in seq)
            has_u = any(base.upper() == "U" for base in seq)
            results.append(not (has_t and has_u))

        return results[0] if len(results) == 1 else results

    results = []
    for seq in sequences:
        valid_chars = all(base.upper() in {"A", "T", "G", "C", "U"} for base in seq)
        if not valid_chars:
            raise ValueError(f"Invalid nucleic acid sequence: {seq}")

        has_t = any(base.upper() == "T" for base in seq)
        has_u = any(base.upper() == "U" for base in seq)
        if has_t and has_u:
            raise ValueError(f"Mixed DNA/RNA sequence: {seq}")

        is_dna = has_t and not has_u
        is_rna = has_u and not has_t

        if operation == "transcribe":
            if not is_dna:
                raise ValueError(f"Cannot transcribe non-DNA sequence: {seq}")
            transcribed = []
            for base in seq:
                if base == "T":
                    transcribed.append("U")
                elif base == "t":
                    transcribed.append("u")
                else:
                    transcribed.append(base)
            results.append("".join(transcribed))

        elif operation == "reverse":
            results.append(seq[::-1])

        elif operation == "complement":
            complement_map_dna = {
                "A": "T",
                "T": "A",
                "G": "C",
                "C": "G",
                "a": "t",
                "t": "a",
                "g": "c",
                "c": "g",
            }
            complement_map_rna = {
                "A": "U",
                "U": "A",
                "G": "C",
                "C": "G",
                "a": "u",
                "u": "a",
                "g": "c",
                "c": "g",
            }

            complement_seq = []
            for base in seq:
                if is_dna:
                    complement_seq.append(complement_map_dna[base])
                else:
                    complement_seq.append(complement_map_rna[base])
            results.append("".join(complement_seq))

        elif operation == "reverse_complement":
            complement_map_dna = {
                "A": "T",
                "T": "A",
                "G": "C",
                "C": "G",
                "a": "t",
                "t": "a",
                "g": "c",
                "c": "g",
            }
            complement_map_rna = {
                "A": "U",
                "U": "A",
                "G": "C",
                "C": "G",
                "a": "u",
                "u": "a",
                "g": "c",
                "c": "g",
            }

            complement_seq = []
            for base in seq:
                if is_dna:
                    complement_seq.append(complement_map_dna[base])
                else:
                    complement_seq.append(complement_map_rna[base])

            results.append("".join(complement_seq)[::-1])

    return results[0] if len(results) == 1 else results


def filter_fastq(
    input_fastq: str,
    output_fastq: str,
    gc_bounds: tuple[float, float] | float = (0, 100),
    length_bounds: tuple[int, int] | int = (0, 2**32),
    quality_threshold: float = 0
) -> None:
    return filter_fastq(input_fastq, output_fastq, gc_bounds, length_bounds, quality_threshold)
