import os

def convert_multiline_fasta_to_oneline(input_fasta: str, output_fasta: str):
    
    """
    
    The function converts a multiline format FASTA-file to a oneline format FASTA-file

    Arguments:
    input_fasta - The path to input FASTA-file: str.
    output_fasta - The path to output FASTA-file: str.
    
    """
    
    with (open(input_fasta, "r") as input_file, open(output_fasta, "w") as output_file):
                
        first_read = input_file.readline()
        output_file.write(first_read)
        
        for line in input_file:
            if line.startswith(">"):
                output_file.write("\n")
                output_file.write(line)
            else:
                output_file.write(line.rstrip())


def parse_blast_output(input_file: str, output_file: str):
    
    """
    
    The function selects names of proteins closest to query protein and writes them to a new file in alphabetical order.

    Arguments:
    input_file - The path to input TXT-file: str.
    output_file - The path to output TXT-file: str.
    
    """
    
    names_proteins = list()
    
    with open(input_file, 'r') as input_txt, open(output_file, 'w') as output_txt:
        
        for line in input_txt:
            if line.startswith('Sequences producing significant alignments:'):
                end = input_txt.readline().find('Scientific')
                input_txt.readline()
                names_proteins.append(input_txt.readline()[:end] + "\n")
        
        names_proteins.sort()       
        
        for name in names_proteins:
            output_txt.write(name)

