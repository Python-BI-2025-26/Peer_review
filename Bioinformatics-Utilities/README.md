# Bioinformatics-Utilities

A concise Python package providing basic nucleotide sequence operations (DNA/RNA type checking, transcription, reverse, complement, reverse complement) and filtering of reads in FASTQ format by GC content, length, and average quality threshold.

---

## Features

- Validate sequences as DNA or RNA.
- Transcribe DNA to RNA.
- Reverse, complement, and reverse complement nucleotide sequences.
- Filter FASTQ reads on the fly based on customizable GC content range, sequence length, and average Phred+33 quality score, using input and output FASTQ file paths.
- Convert multiline FASTA files to single-line format.
- Parse BLAST output files to extract protein descriptions from significant alignments.

---

## Modules Overview

### sequence_tools.py

Provides fundamental nucleotide sequence operations:

- `is_nucleic_acid(seq: str) -> bool`: Checks if a sequence is DNA or RNA by validating nucleotide characters.
- `transcribe(seq: str) -> str`: Transcribes DNA to RNA by replacing 'T' with 'U'.
- `reverse(seq: str) -> str`: Returns the reversed sequence.
- `complement(seq: str) -> str`: Returns the complement sequence with automatic detection of DNA or RNA type.
- `reverse_complement(seq: str) -> str`: Returns the reverse complement sequence.

These tools facilitate basic nucleotide sequence analyses by verifying sequence types and generating complement/reverse sequences.

### filtering.py

Provides sequence quality filtering functions for FASTQ reads:

- `gc_content(sequence: str) -> float`: Calculates GC content percentage.
- `average_quality(quality_string: str) -> float`: Calculates average Phred+33 quality score.
- `filter_fastq_on_the_fly(input_fastq: str, output_fastq: str, gc_bounds, length_bounds, quality_threshold)`: Efficiently filters FASTQ files by GC content, sequence length, and quality threshold, writing filtered reads to an output file.
- Contains additional helper functions to read and write FASTQ files as dictionaries.

Enables memory-efficient filtering of sequencing reads based on customizable quality metrics.

### bio_files_processor.py

Provides utilities for handling common bioinformatics file formats:

- `convert_multiline_fasta_to_oneline(input_fasta: str, output_fasta: Optional[str] = None)`: Converts multi-line FASTA files to a single-line per sequence format for easier downstream processing.
- `parse_blast_output(input_file: str, output_file: Optional[str] = None)`: Parses BLAST output text files to extract first protein descriptions per query from significant alignments, saving a sorted unique list to the output file.

These functions simplify FASTA preprocessing and extracting meaningful data from BLAST results.

---

## Running sequence tools on nucleotide sequences

Via the `run_dna_rna_tools` function in `main.py`:

```python
from main import run_dna_rna_tools

Example: check if sequences are nucleic acids
result = run_dna_rna_tools("ATCG", "AUGC", "is_nucleic_acid")

Transcribe DNA sequences
rna_seq = run_dna_rna_tools("ATCGT", "transcribe")

Get reverse complements of sequences
rev_comp = run_dna_rna_tools("ATCG", "reverse_complement")

```

Supported procedures (last argument):

- `is_nucleic_acid`
- `transcribe`
- `reverse`
- `complement`
- `reverse_complement`

---

## Filtering FASTQ reads

Use `filter_fastq` from `main.py` by providing input and output FASTQ file paths along with filtering parameters:

```python
from main import filter_fastq

filter_fastq(
input_fastq="input_reads.fastq",
output_fastq="filtered_reads.fastq",
gc_bounds=(40, 60),
length_bounds=(5, 100),
quality_threshold=30
)

```

Parameters:

- `input_fastq`: Path to the input FASTQ file.
- `output_fastq`: Path where filtered reads will be saved.
- `gc_bounds`: Allowed GC content range in %, e.g. `(40, 60)` or a single upper bound `60`.
- `length_bounds`: Allowed sequence length range, e.g. `(50, 150)` or single max length `150`.
- `quality_threshold`: Minimum average Phred+33 quality score (default 0).

---

## Contact

For questions or contributions, please open an issue or contact the maintainer at [lena_parshina5@mail.ru].