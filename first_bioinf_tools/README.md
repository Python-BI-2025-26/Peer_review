# first_bioinf_tool

**first_bioinf_tool** is a tool for working with nucleotide sequences.

Author:

*Zhidkin Roman*, SPbU, Saint-Petersburg, Russia.

## Installation

To work with the program, you can clone it from the repository:
~~~
git clone https://github.com/zhidkinr/first_bioinf_tools.git
~~~
To run the program, use the command:
~~~
python3 first_bioinf_tools.py
~~~

## Program functionality

The program implements two functions:

`run_dna_rna_tools('seq1', 'seq2', ..., 'operation_name')` - implements work with nucleotide sequences. 
It accepts an unlimited number of strings with nucleotide sequences as input. 
But the last one should contain information about the `operation_name` being performed:

- `is_nucleic_acid` - returns the Boolean result of checking the sequence
- `transcribe` — returns the transcribed sequence
- `reverse` — returns the expanded sequence
- `complement` — returns the complementary sequence
- `reverse_complement` — returns the reverse complementary sequence

`filter_fastq(input_fastq, output_fastq, gc_bounds, length_bounds, quality_threshold)` - implements work with nucleotide sequences in the fastq-format:

- `input_fastq` - is a path to input FASTQ-file.
- `output_fastq` - is a path to output FASTQ-file.
- `gc_bounds` - is an interval of GC-content (in percent) for filtering (default is `(0, 100)`). If set as a single number, it defines the upper bound.
- `length_bounds` - is an interval of length for filtering (default is `(0, 2**32)`). If set as a single number, it defines the upper bound.
- `quality_threshold` - is a threshold of mean quality (phred33 scale) (default is `0`).

## Examples of work

Examples of `run_dna_rna_tools` work:

~~~python
run_dna_rna_tools('TTUU', 'is_nucleic_acid') # False
run_dna_rna_tools('ATG', 'transcribe') # 'AUG'
run_dna_rna_tools('ATG', 'reverse') # 'GTA'
run_dna_rna_tools('AtG', 'complement') # 'TaC'
run_dna_rna_tools('ATg', 'reverse_complement') # 'cAT'
run_dna_rna_tools('ATG', 'aT', 'reverse') # ['GTA', 'Ta']
~~~

Examples of `filter_fastq` work:

input_file contains:

~~~
@name1
ATGC
+name1
'????')
@name2
A
+name2
!
@name3
GCGC
+name3
@@@@
~~~

After running `filter_fastq(input_fastq, output_fastq, gc_bounds = (51, 100))` output_file contains:

~~~
@name3
GCGC
+name3
@@@@
~~~

After running `filter_fastq(input_fastq, output_fastq, length_bounds = 4)` output_file contains:

~~~
@name1
ATGC
+name1
'????')
@name2
A
+name2
!
@name3
GCGC
+name3
@@@@
~~~

After running `filter_fastq(input_fastq, output_fastq, quality_threshold = 30)` output_file contains:

~~~
@name1
ATGC
+name1
'????')
@name2
A
+name2
!
~~~


