from typing import Dict, Tuple, Union, Optional
import os


def gc_content(sequence: str) -> float:
    """
    Calculates GC-content percentage of the given nucleotide sequence.

    Args:
        sequence (str): Nucleotide sequence.

    Returns:
        float: GC content as a percentage (0 to 100).
    """
    gc_count = sum(1 for nt in sequence if nt in "GCgc")
    if not sequence:
        return 0
    return (gc_count / len(sequence)) * 100


def average_quality(quality_string: str) -> float:
    """
    Calculates the average quality score of a read on the Phred+33 scale.

    Args:
        quality_string (str): Quality string encoded in Phred+33 format.

    Returns:
        float: Average quality score.
    """
    scores = [ord(char) - 33 for char in quality_string]
    if not scores:
        return 0
    return sum(scores) / len(scores)


def in_bounds(
    value: float,
    bounds: Optional[Union[Tuple[float, float], float]],
    default_bounds: Tuple[float, float],
) -> bool:
    """
    Checks if a value is within the specified bounds.

    Args:
        value (float): Value to check.
        bounds (tuple or float, optional): Range bounds or upper bound.
        default_bounds (tuple): Default bounds to use if 'bounds' is None.

    Returns:
        bool: True if value falls within bounds, otherwise False.
    """
    if bounds is None:
        bounds = default_bounds
    if isinstance(bounds, (int, float)):
        lower, upper = 0, bounds
    else:
        lower, upper = bounds
    return lower <= value <= upper


def filter_fastq_dict(
    seqs: Dict[str, Tuple[str, str]],
    gc_bounds: Optional[Union[Tuple[float, float], float]] = (0, 100),
    length_bounds: Optional[Union[Tuple[int, int], int]] = (0, 2**32),
    quality_threshold: float = 0,
) -> Dict[str, Tuple[str, str]]:
    """
    Filters dictionary of sequences by GC content, length, and average quality.

    Args:
        seqs (dict): Dictionary of sequences, keys are sequence names, values are tuples (sequence, quality).
        gc_bounds (tuple or float, optional): Allowed GC content range or upper bound (default (0, 100)).
        length_bounds (tuple or int, optional): Allowed sequence length range or upper bound (default (0, 2**32)).
        quality_threshold (float, optional): Minimum average Phred quality score (default 0).

    Returns:
        dict: Filtered dictionary of sequences satisfying all criteria.
    """
    filtered: Dict[str, Tuple[str, str]] = {}
    for name, (seq, qual) in seqs.items():
        gc = gc_content(seq)
        length = len(seq)
        avg_qual = average_quality(qual)

        if (
            in_bounds(gc, gc_bounds, (0, 100))
            and in_bounds(length, length_bounds, (0, 2**32))
            and avg_qual >= quality_threshold
        ):
            filtered[name] = (seq, qual)
    return filtered


def read_fastq(file_path: str) -> Dict[str, Tuple[str, str]]:
    """
    Reads a FASTQ file and converts it to a dictionary.

    Args:
        file_path (str): Path to the FASTQ file.

    Returns:
        dict: Dictionary where keys are sequence names and values are tuples (sequence, quality).

    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"FASTQ file not found: {file_path}")

    sequences = {}

    with open(file_path, "r") as file:
        while True:
            # Read sequence identifier
            identifier_line = file.readline().strip()
            if not identifier_line:
                break  # End of file

            if not identifier_line.startswith("@"):
                raise ValueError(
                    f"Invalid FASTQ format: expected '@' at line start, got '{identifier_line}'"
                )

            # Read sequence
            sequence_line = file.readline().strip()

            # Read separator line - может содержать дополнительную информацию после +
            separator_line = file.readline().strip()
            if not separator_line.startswith("+"):
                raise ValueError(
                    f"Invalid FASTQ format: expected '+' at line start, got '{separator_line}'"
                )

            # Read quality scores
            quality_line = file.readline().strip()

            if len(sequence_line) != len(quality_line):
                raise ValueError(
                    f"Sequence and quality length mismatch for {identifier_line}"
                )

            # Use identifier without '@' as key
            seq_id = identifier_line[1:]
            sequences[seq_id] = (sequence_line, quality_line)

    return sequences


def write_fastq(sequences: Dict[str, Tuple[str, str]], output_path: str) -> None:
    """
    Writes sequences to a FASTQ file.

    Args:
        sequences (dict): Dictionary of sequences to write.
        output_path (str): Path for the output FASTQ file.

    """
    # Create output directory if it doesn't exist
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    # Check if file exists to prevent accidental overwrite
    if os.path.exists(output_path):
        raise ValueError(
            f"Output file already exists: {output_path}. "
            "To prevent data loss, please choose a different filename."
        )

    with open(output_path, "w") as file:
        for seq_id, (sequence, quality) in sequences.items():
            file.write(f"@{seq_id}\n")
            file.write(f"{sequence}\n")
            file.write("+\n")
            file.write(f"{quality}\n")


def filter_fastq_on_the_fly(
    input_fastq: str,
    output_fastq: str,
    gc_bounds: Optional[Union[Tuple[float, float], float]] = (0, 100),
    length_bounds: Optional[Union[Tuple[int, int], int]] = (0, 2**32),
    quality_threshold: float = 0,
) -> None:
    """
    Filters FASTQ file on the fly, processing one sequence at a time to save memory.

    Args:
        input_fastq (str): Path to input FASTQ file.
        output_fastq (str): Path to output FASTQ file.
        gc_bounds (tuple or float, optional): Allowed GC content range or upper bound.
        length_bounds (tuple or int, optional): Allowed sequence length range or upper bound.
        quality_threshold (float, optional): Minimum average Phred quality score.

    """
    if not os.path.exists(input_fastq):
        raise FileNotFoundError(f"Input FASTQ file not found: {input_fastq}")

    if os.path.exists(output_fastq):
        raise ValueError(f"Output file already exists: {output_fastq}")

    # Create output directory if it doesn't exist
    output_dir = os.path.dirname(output_fastq)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(input_fastq, "r") as infile, open(output_fastq, "w") as outfile:
        while True:
            # Read one complete FASTQ record
            identifier_line = infile.readline()
            if not identifier_line:
                break  # End of file

            sequence_line = infile.readline().strip()
            separator_line = infile.readline().strip()
            quality_line = infile.readline().strip()

            # Validate FASTQ format
            if (
                not identifier_line.startswith("@")
                or not separator_line.startswith("+")
                or len(sequence_line) != len(quality_line)
            ):
                continue  # Skip invalid records

            # Extract sequence ID without '@'
            seq_id = identifier_line[1:].strip()

            # Check filtering criteria
            gc = gc_content(sequence_line)
            length = len(sequence_line)
            avg_qual = average_quality(quality_line)

            if (
                in_bounds(gc, gc_bounds, (0, 100))
                and in_bounds(length, length_bounds, (0, 2**32))
                and avg_qual >= quality_threshold
            ):

                # Write the filtered record
                outfile.write(identifier_line)
                outfile.write(f"{sequence_line}\n")
                outfile.write(f"{separator_line}\n")
                outfile.write(f"{quality_line}\n")
