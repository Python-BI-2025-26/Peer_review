import add_modules.fastq as fastq
import add_modules.rna_dna as rna_dna

def run_dna_rna_tools(*sequences: str):
    
    """
    
    The function allows you to perform basic operations with nucleotide sequences.
    
    Arguments:
    sequences - Strings of nucleotide sequences, the last one MUST BE the name* of the operation being performed: str
    
    *Names of performing operations:
        'is_nucleic_acid' - determines whether a given string is a nucleotide sequence
        'transcribe' - transcribes the input sequence in the same direction
        'reverse' - reverses the input sequence in the same direction
        'complement' - generates a complementary sequence based on the input sequence in the same direction
        'reverse_complement' - generates a complementary sequence based on the input sequence in the opposite direction
    
    Returns str.
    
    """
    
    # Saving sequences and the function name
    *sequences, function = sequences
    
    dict_functions = {
    "is_nucleic_acid": rna_dna.is_nucleic_acid,
    "transcribe": rna_dna.transcribe,
    "reverse": rna_dna.reverse,
    "complement": rna_dna.complement,
    "reverse_complement": rna_dna.reverse_complement
    }
    
    output = list()
    num_of_seq = 0
    
    # Choosing the right function and saving its results
    for sequence in sequences:
        num_of_seq += 1
        if dict_functions[function](sequence) == None:
            print(f"Error in {num_of_seq} sequence :{sequence}")
        else:
            output.append(dict_functions[function](sequence))
    
    # Return output
    if len(output) == 1:
        return output[0]
    else:
        return output

def filter_fastq(input_fastq: str, output_fastq: str, gc_bounds: int | tuple=(0, 100), length_bounds: int | tuple=(0, 2**32), quality_threshold: int=0):
    
    """
    
    The function allows you to filter reads by GC-content, length, and average quality.
    
    Arguments:    
    input_fastq - The path to input FASTQ-file: str.
    output_fastq - The path to output FASTQ-file: str.
    gc_bounds - An interval of GC-content (in percent) for filtering (default is `(0, 100)`); if set as a single number, it defines the upper bound: int \ tuple.
    length_bounds - An interval of length for filtering (default is `(0, 2**32)`); if set as a single number, it defines the upper bound: int \ tuple.
    quality_threshold - A threshold of mean quality (phred33 scale) (default is `0`): int.
    
    """
    
    seq = {}
    number_read = 0
    end_file = False
    if isinstance(gc_bounds, (int, float)):
        gc_bounds = (0, gc_bounds)
    if isinstance(length_bounds, (int, float)):
        length_bounds = (0, length_bounds)
    
    while not end_file:
        seq, end_file = fastq.fastq_read(input_fastq, number_read)
        
        for name, (sequence, quality) in seq.items():
        
            if (fastq.gc_counting(sequence, gc_bounds[0], gc_bounds[1])) and (fastq.length_counting(sequence, length_bounds[0], length_bounds[1])) and (fastq.quality_counting(quality, quality_threshold)):
                fastq.fastq_write(output_fastq, name, sequence, quality)
        
        number_read += 1
    
    return

