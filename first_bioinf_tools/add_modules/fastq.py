import os

def gc_counting(sequence: str, gc_bounds_min: int | float, gc_bounds_max: int | float):
    
    """
    
    The function determines whether the sequence is within the specified limits of GC-content
    
    Arguments:
    sequence - A sequence to filter out: str
    gc_bounds_min - Minimum GC-content of sequence: int | float
    gc_bounds_max - Maximum GC-content of sequence: int | float
    
    Returns bool.
    
    """
    
    sequence = sequence.upper()
    
    count_gc = (sequence.count('G') + sequence.count('C')) * 100 / len(sequence)

    return (gc_bounds_min <= count_gc <= gc_bounds_max)


def length_counting(sequence: str, length_bounds_min: int, length_bounds_max: int):
    
    """
    
    The function determines whether the sequence is within the specified limits of length
    
    Arguments:
    sequence - A sequence to filter out: str
    length_bounds_min - Minimum sequence length: int
    length_bounds_max - Maximum sequence length: int
    
    Returns bool.
    
    """
    
    return (length_bounds_min <= len(sequence) <= length_bounds_max)


def quality_counting(quality: str, quality_threshold: int | float):
    
    """
    
    The function determines whether mean quality of sequence is greater than the specified limit of quality (phred33)
    
    Arguments:
    quality - A sequence to filter out: str
    quality_threshold - Minimum mean quality of sequence: int | float
    
    Returns bool.
    
    """
    
    mean_quality = 0
    
    for index in range(len(quality)):
        mean_quality += (ord(quality[index]) - 33)
        
    mean_quality /= len(quality)
    
    return (mean_quality >= quality_threshold)


def fastq_read(input_fastq: str, number_read: int):
    
    """
    
    The function allows to read information on a single read from FASTQ-file.
    
    Arguments:
    input_fastq - The path to input FASTQ-file: str.
    number_read - The number of read number to be extracted from FASTQ-file: int.
    
    Returns dict, bool.
    
    """
    
    name = ""
    sequence = ""
    quality = ""
    end_file = False
    full_read = {}
    
    with open(input_fastq, 'r') as fastq_file:
        for i in range(0, number_read * 4):
            fastq_file.readline()
            
        name = fastq_file.readline()
        
        if not (name == ""):
            sequence = fastq_file.readline()
            fastq_file.readline()
            quality = fastq_file.readline()
            full_read[name.replace("\n", "")] = (sequence.replace("\n", ""), quality.replace("\n", ""))
        else:
            end_file = True
            
    return full_read, end_file

def fastq_write(output_fastq: str, name: str, sequence: str, quality: str):
    
    """
    
    The function allows to write information on a single read to FASTQ-file.
    
    Arguments:
    output_fastq - The path to output FASTQ-file: str.
    name - Name of read number to be written to FASTQ-file: str.
    sequence - Nucleotide sequence of read to be written to FASTQ-file: str.
    quality - Quality sequence of read to be written to FASTQ-file: str.
    
    """
    
    if not(os.path.isdir("filtered")):
        os.makedirs("filtered")    
    
    output_fastq_in_dir = os.path.join("filtered", output_fastq)
    
    with open(output_fastq_in_dir, 'a') as fastq_file:
        fastq_file.write(name + "\n")
        fastq_file.write(sequence + "\n")
        fastq_file.write(name.replace('@', '+') + "\n")
        fastq_file.write(quality + "\n")

