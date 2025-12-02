from typing import Optional
import os


def convert_multiline_fasta_to_oneline(
    input_fasta: str, output_fasta: Optional[str] = None
) -> None:
    """
    Converts a multiline FASTA file to single-line format.

    Args:
        input_fasta (str): Path to input FASTA file with multiline sequences.
        output_fasta (str, optional): Path to output FASTA file. If None, creates a default name.

    """
    if not os.path.exists(input_fasta):
        raise FileNotFoundError(f"FASTA file not found: {input_fasta}")

    if output_fasta is None:
        base_name = os.path.splitext(input_fasta)[0]
        output_fasta = f"{base_name}_oneline.fasta"

    if os.path.exists(output_fasta):
        raise ValueError(
            f"Output file already exists: {output_fasta}. "
            "To prevent data loss, please choose a different filename."
        )

    output_dir = os.path.dirname(output_fasta)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(input_fasta, "r") as infile, open(output_fasta, "w") as outfile:
        current_header = None
        current_sequence = []

        for line in infile:
            line = line.strip()

            if line.startswith(">"):
                if current_header is not None:
                    full_sequence = "".join(current_sequence)
                    outfile.write(f"{current_header}\n{full_sequence}\n")

                current_header = line
                current_sequence = []
            else:
                current_sequence.append(line)

        if current_header is not None:
            full_sequence = "".join(current_sequence)
            outfile.write(f"{current_header}\n{full_sequence}\n")


def parse_blast_output(input_file: str, output_file: Optional[str] = None) -> None:
    """
    Parse BLAST output file and extract protein descriptions from significant alignments.

    Args:
        input_file (str): Path to the input BLAST output text file.
        output_file (Optional[str]): Path to the output file. If None, creates a file with
            the same name as input file plus '_parsed.txt' suffix.
    """
    if not os.path.exists(input_file):
        raise FileNotFoundError(f"Input file not found: {input_file}")

    if output_file is None:
        base_name = os.path.splitext(input_file)[0]
        output_file = f"{base_name}_parsed.txt"

    proteins = []
    in_significant_section = False
    header_passed = False
    current_query_first_protein = None

    with open(input_file, "r", encoding="utf-8") as infile:
        for line in infile:
            line = line.rstrip()

            if line.startswith("Query=") or line.startswith("Query #"):
                if current_query_first_protein is not None:
                    proteins.append(current_query_first_protein)
                    current_query_first_protein = None
                in_significant_section = False
                header_passed = False

            elif line.startswith("Sequences producing significant alignments:"):
                in_significant_section = True
                header_passed = False
                current_query_first_protein = None

            elif in_significant_section and line.startswith("Alignments:"):
                if current_query_first_protein is not None:
                    proteins.append(current_query_first_protein)
                    current_query_first_protein = None
                in_significant_section = False

            elif in_significant_section and any(
                keyword in line
                for keyword in ["Description", "Scientific Name", "Max Score"]
            ):
                header_passed = True
                continue

            elif (
                in_significant_section
                and header_passed
                and line
                and not line.startswith(" ")
            ):
                if current_query_first_protein is None:
                    description = line[:60].strip()
                    if description.endswith("..."):
                        description = description[:-3].strip()
                    if description and not description.isspace():
                        current_query_first_protein = description

        if current_query_first_protein is not None:
            proteins.append(current_query_first_protein)

    unique_proteins = sorted(set(proteins))

    with open(output_file, "w", encoding="utf-8") as outfile:
        for protein in unique_proteins:
            outfile.write(f"{protein}\n")
