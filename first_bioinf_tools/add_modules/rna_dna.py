def is_nucleic_acid(sequence: str):
    
    """
    
    The function determines whether a given string is a nucleotide sequence
    
    Arguments:
    sequence - A string of a nucleotide sequence: str
    
    Returns bool.
    
    """
    
    sequence = sequence.upper()

    set_chars = set(sequence)
    set_nucls = set("ATGCU")
    set_prohib_nucls = set("TU")

    is_nucl = (set_chars <= set_nucls) and not(set_prohib_nucls <= set_chars)
        
    return is_nucl


def transcribe(sequence: str):
    
    """
    
    The function transcribes the input sequence in the same direction
    
    Arguments:
    sequence - A string of a nucleotide sequence: str
    
    Returns str.
    
    """
    
    if is_nucleic_acid(sequence):

        sequence = sequence.replace("T", "U")
        sequence = sequence.replace("t", "u")
        return sequence

    else:
        return None


def reverse(sequence: str):
    
    """
    
    The function reverses the input sequence in the same direction
    
    Arguments:
    sequence - A string of a nucleotide sequence: str
    
    Returns str.
    
    """
    
    if is_nucleic_acid(sequence):      
        return sequence[::-1]      
    else:
        return None


def complement(sequence: str):
    
    """
    
    The function generates a complementary sequence based on the input sequence in the same direction
    
    Arguments:
    sequence - A string of a nucleotide sequence: str
    
    Returns str.
    
    """

    comp_sequence = str()

    if is_nucleic_acid(sequence):
        if ("T" in sequence) or ("t" in sequence):
            comp_rule = {
            "A": "T",
            "T": "A",
            "C": "G",
            "G": "C",
            "a": "t",
            "t": "a",
            "c": "g",
            "g": "c",}
        else:
            comp_rule = {
            "A": "U",
            "U": "A",
            "C": "G",
            "G": "C",
            "a": "u",
            "u": "a",
            "c": "g",
            "g": "c",}
        
        for nucleotide in sequence:
            comp_sequence += comp_rule[nucleotide]

        return comp_sequence

    else:
        return None


def reverse_complement(sequence: str):
    
    """
    
    The function generates a complementary sequence based on the input sequence in the opposite direction
    
    Arguments:
    sequence - A string of a nucleotide sequence: str
    
    Returns str.
    
    """

    if is_nucleic_acid(sequence):
        return complement(reverse(sequence))
    else:
        return None

