# bio_modules/fastq_tools.py
import os


# Functions to read FASTQ files
def read_fastq(input_fastq: str):
    """
    Generator to read FASTQ file record by record.

    Yields:
    (read_id, sequence, quality)
    - read_id (str): Identifier of the read;
    - sequence (str): Nucleotide sequence;
    - quality (str): Quality scores.

    Raises:
    - ValueError if file format is invalid.
    """
    with open(input_fastq, "r") as file:
        while True:
            header = file.readline().strip()
            if not header:
                break
            sequence = file.readline().strip()
            plus = file.readline().strip()
            quality = file.readline().strip()

            if not (header.startswith("@") and plus.startswith("+")):
                raise ValueError("Invalid FASTQ file")

            read_id = header[1:]
            yield read_id, sequence, quality


def read_fastq_file(input_fastq: str) -> dict[str, tuple[str, str]]:
    """
    Read entire FASTQ file into memory.

    Warning: Memory-intensive for large files.

    Returns:
    {read_id: (sequence, quality)}
    - Dictionary with read_id as key, (sequence, quality) as values.
    """
    reads = {}
    with open(input_fastq, "r") as fastq:
        while True:
            header = fastq.readline().strip()
            if not header:
                break
            sequence = fastq.readline().strip()
            plus = fastq.readline().strip()
            quality = fastq.readline().strip()

            if not (header.startswith("@") and plus.startswith("+")):
                raise ValueError("Invalid FASTQ file")

            read_id = header[1:]
            reads[read_id] = (sequence, quality)
    return reads


# Functions to parse parameters, prepare and write output
def parse_bounds(bounds, default_min: int = 0):
    """
    Parse filtering bound.

    Args:
        bounds: int or tuple with bounds
        default_min: minimum value by default

    Returns:
        Tuple with min and max values
    """
    if isinstance(bounds, (int, float)):
        return default_min, float(bounds)
    return bounds


def prepare_output_path(output_fastq: str) -> str:
    """
    Prepare and validate output file path.

    Created 'output_files/filtered' directory if needed.
    Prevents overwriting existing files.
    """
    os.makedirs("output_files/filtered", exist_ok=True)
    full_path = os.path.join("output_files", "filtered", output_fastq)

    if os.path.exists(full_path):
        raise FileExistsError(f"File '{full_path}' already exists.")

    return full_path


def write_fastq_file(output_path: str, reads: dict[str, tuple[str, str]]) -> None:
    """
    Write filtered reads to a new FASTQ file.

    Args:
    {read_id: (sequence, quality)}
    - output_path (str): Filename for output;
    - reads(dict): Filtered reads to write.

    Raises:
    - FileExistsError if output file already exists.
    """
    os.makedirs("output_files/filtered", exist_ok=True)
    full_path = os.path.join("output_files", "filtered", output_path)

    if os.path.exists(full_path):
        raise FileExistsError(
            f"File '{full_path}' already exists. Choose a different name."
        )

    with open(full_path, "w") as fastq:
        for read_id, (sequenece, quality) in reads.items():
            fastq.write(f"@{read_id}\n{sequenece}\n+\n{quality}\n")


# Functions for sequence and quality analysis
def convert_phred33_to_qs(char: str) -> int:
    """Convert Pred33 ASCII character to quality score."""
    return ord(char) - 33


def calculate_average_qs(quality_str: str) -> float:
    """
    Calculate average quality score from Phred33-encoded string.

    Returns 0 for empty quality string.
    """
    scores = [convert_phred33_to_qs(c) for c in quality_str]
    return sum(scores) / len(scores) if scores else 0


def calculate_gc(seq: str) -> float:
    """
    Calculate GC content percentage in a sequence.

    Returns 0 for empty sequence.
    """
    if not seq:
        return 0
    gc_count = sum(1 for base in seq.upper() if base in "GC")
    return (gc_count / len(seq)) * 100


# Filtering functions
def filter_fastq_dict(
    seqs: dict[str, tuple[str, str]],
    gc_bounds=(0, 100),
    length_bounds=(0, 2**32),
    quality_threshold: float = 0,
) -> dict[str, tuple[str, str]]:
    """
    Filter FASTQ sequences based on multiple criteris.

    Filter criteris:
    - GC content percentage;
    - Sequence length;
    - Average quality score.

    Parameters:
    - seqs: dict[id] = (sequence, quality_string)
    - gc_bounds: tuple (min_gc, max_gc) in %, or float for upper bound only
    - length_bounds: tuple (min_len, max_len), or int for upper bound only
    - quality_threshold: float - minimum average QS allowed

    Returns filtered reads dictionary.
    """
    gc_min, gc_max = parse_bounds(gc_bounds)
    len_min, len_max = parse_bounds(length_bounds)

    passed_reads = {}

    for seq_id, (sequence, quality) in seqs.items():
        gc = calculate_gc(sequence)
        average_quality = calculate_average_qs(quality)
        length = len(sequence)

        if not (gc_min <= gc <= gc_max):
            continue
        if not (len_min <= length <= len_max):
            continue
        if average_quality < quality_threshold:
            continue

        passed_reads[seq_id] = (sequence, quality)

    return passed_reads


def filter_fastq(
    input_fastq: str,
    output_fastq: str,
    gc_bounds=(0, 100),
    length_bounds=(0, 2**32),
    quality_threshold: float = 0,
) -> None:
    """
    FASTQ filtering function.

    Reads file, filters reads, writes results.

    Args:
    - input_fastq: Path to input FASTQ file;
    - output_fastq: Filtered output filename;
    - Filtering parameters with default values
    """
    seqs = read_fastq_file(input_fastq)
    filtered = filter_fastq_dict(seqs, gc_bounds, length_bounds, quality_threshold)
    write_fastq_file(output_fastq, filtered)


def filter_fastq_generator(
    input_fastq: str,
    output_fastq: str,
    gc_bounds=(0, 100),
    length_bounds=(0, 2**32),
    quality_threshold: float = 0,
) -> None:
    """
    Memory-efficient FASTQ filtering using generator.

    Processes reads one-by-one without loading entire file.
    Writes filtered reads directly to output file.
    """
    full_path = prepare_output_path(output_fastq)

    gc_min, gc_max = parse_bounds(gc_bounds)
    len_min, len_max = parse_bounds(length_bounds)

    passed = 0
    with open(full_path, "w") as output_file:
        for read_id, sequence, quality in read_fastq(input_fastq):
            gc = calculate_gc(sequence)
            average_quality = calculate_average_qs(quality)
            length = len(sequence)

            if not (gc_min <= gc <= gc_max):
                continue
            if not (len_min <= length <= len_max):
                continue
            if average_quality < quality_threshold:
                continue

            output_file.write(f"@{read_id}\n{sequence}\n+\n{quality}\n")
            passed += 1
