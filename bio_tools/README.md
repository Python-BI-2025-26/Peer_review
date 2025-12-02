# BioTools: Bioinformatics Utility Package

My first modular Python package for bioinformatics tasks, developed as part of a Python course assignment.

## Requirements
- Python 3.10+
- No external dependencies, uses Python standard library only

## Installation :floppy_disk:
```bash
git clone https://github.com/NMMaskimow/bio_tools.git
cd bio_tools
```

## Modules

### DNA/RNA Tools (`dna_rna_tools`) :dna: 
#### `run_dna_rna_tools(*sequences, operation)`
Performs operations on one or more DNA/RNA sequences.

**Supported operations:**
- `is_nucleic_acid` — validates DNA or RNA sequences (case-insensitive)
- `transcribe` — converts DNA to RNA (T → U), preserve letter case
- `reverse` — reverses sequence, preserve letter case
- `complement` — returns complement (RNA input → cDNA), preserve letter case
- `reverse_complement` — combines reverse and complement, preserve letter case

**Examples:**
```python
from bio_modules.dna_rna_tools import run_dna_rna_tools
# Single sequence operations
run_dna_rna_tools("ATG", "transcribe")           # 'AUG'
run_dna_rna_tools("AtG", "complement")           # 'TaC'
run_dna_rna_tools("ATGC", "reverse_complement")  # 'GCAT'
```

### FASTQ Tools (`fastq_tools`) :memo:
#### FASTQ Filtering Functions

Two filtering approaches are available:
- `filter_fastq()`: Dictionary-based filtering
- `filter_fastq_generator()`: Memory-efficient generator-based filtering

**Parameters:**
- `input_fastq`: Path to input FASTQ file
- `output_fastq`: Path for filtered output file
- `gc_bounds`: GC content range (%) or upper bound (default: 0-100%)
- `length_bounds`: Sequence length range or upper bound (default: 0-2^32)
- `quality_threshold`: Minimum average Phred+33 quality score (default: 0)

**Example:**
```python
from bio_modules.fastq_tools import filter_fastq_generator

filter_fastq_generator(
    input_fastq="example.fastq",
    output_fastq="filtered.fastq",
    gc_bounds=(40, 60),
    length_bounds=(20, 150),
    quality_threshold=30
)
```

#### Performance Comparison :stopwatch:
A performance test script (`filter_fastq_performance_test.py`) is included to compare:
- Memory usage
- Processing time
- Filtering effectiveness between dictionary-based and generator-based filtering approaches
It writes test results to log file.

### Additional Utilities
#### FASTA Conversion (`convert_multiline_fasta_to_oneline`)
Converts multi-line FASTA files to a compact single-line format.

**Features:**
- Preserves original sequence headers
- Combines multi-line sequences into single lines
- Optional custom output file naming

**Example:**
```python
from bio_files_processor import convert_multiline_fasta_to_oneline

convert_multiline_fasta_to_oneline(
    input_fasta_path="multiline.fasta", 
    output_fasta_path="oneline.fasta"
)
```

#### BLAST Output Parser (`parse_blast_output`) :microscope:
Extracts and sorts top hit descriptions from BLAST output files.

**Features:**
- Parses BLAST results
- Retrieves first significant alignment for each query
- Sorts results alphabetically

**Example:**
```python
from bio_files_processor import parse_blast_output

parse_blast_output(
    input_file_path="blast_results.txt", 
    output_file_path="top_hits.txt"
)
```

## Contributing
Contributions, issues, and feature requests are welcome!
