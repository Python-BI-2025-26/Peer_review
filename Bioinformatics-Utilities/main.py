from typing import Dict, Tuple, Union, Optional
from modules.sequence_tools import (
    is_nucleic_acid,
    transcribe,
    reverse,
    complement,
    reverse_complement,
)
from modules.filtering import (
    gc_content,
    average_quality,
    in_bounds,
    filter_fastq_dict,
    read_fastq,
    write_fastq,
    filter_fastq_on_the_fly,
)


def run_dna_rna_tools(*args: str):
    """
    Runs a specified procedure on provided sequences.

    Args:
        *args (str): One or more nucleotide sequences followed by the procedure name
                     ('is_nucleic_acid', 'transcribe', 'reverse', 'complement', 'reverse_complement').

    Returns:
        bool, str, or list: Result(s) of the procedure for each input sequence. Single return if one sequence.
    """
    if len(args) < 2:
        return False

    procedure = args[-1]
    sequences = args[:-1]

    results = []
    for seq in sequences:
        valid = is_nucleic_acid(seq)
        if not valid:
            if procedure == "is_nucleic_acid":
                results.append(False)
            else:
                results.append(False)
            continue

        if procedure == "is_nucleic_acid":
            results.append(True)
        elif procedure == "transcribe":
            results.append(transcribe(seq))
        elif procedure == "reverse":
            results.append(reverse(seq))
        elif procedure == "complement":
            results.append(complement(seq))
        elif procedure == "reverse_complement":
            results.append(reverse_complement(seq))
        else:
            raise ValueError(f"Неизвестная процедура: {procedure}")

    if len(results) == 1:
        return results[0]
    return results


def filter_fastq(
    input_fastq: str,
    output_fastq: str,
    gc_bounds: Optional[Union[Tuple[float, float], float]] = (0, 100),
    length_bounds: Optional[Union[Tuple[int, int], int]] = (0, 2**32),
    quality_threshold: float = 0,
    on_the_fly: bool = False,
) -> None:
    """
    Filters FASTQ sequences by GC content, length, and average quality thresholds.

    Args:
        input_fastq (str): Path to input FASTQ file.
        output_fastq (str): Path to output FASTQ file.
        gc_bounds (tuple or float, optional): Allowed GC content range or upper bound (default (0, 100)).
        length_bounds (tuple or int, optional): Allowed sequence length range or upper bound (default (0, 2**32)).
        quality_threshold (float, optional): Minimum average Phred quality score (default 0).
        on_the_fly (bool, optional): If True, process sequences one by one to save memory (default False).

    Returns:
        None
    """
    if on_the_fly:
        filter_fastq_on_the_fly(
            input_fastq, output_fastq, gc_bounds, length_bounds, quality_threshold
        )
    else:
        seqs = read_fastq(input_fastq)
        filtered_seqs = filter_fastq_dict(
            seqs, gc_bounds, length_bounds, quality_threshold
        )
        write_fastq(filtered_seqs, output_fastq)
