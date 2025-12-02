# bio_files_processor.py

import os


## Function to convert multiline FASTA file by merging sequences under the same header in one line
def read_multiline_fasta(input_fasta_path: str) -> list[tuple[str, str]]:
    """
    Reads a multiline FASTA file and returns a list of (header, sequence)" tuples.
    Sequences spanning multiple lines are concatenated into a single string.
    """
    fasta_records = []
    current_header = None
    current_sequence_parts = []

    with open(input_fasta_path, "r") as fasta_file:
        for line in fasta_file:
            line = line.strip()
            if line.startswith(">"):
                if current_header is not None:
                    sequence = "".join(current_sequence_parts)
                    fasta_records.append((current_header, sequence))
                current_header = line
                current_sequence_parts = []
            else:
                current_sequence_parts.append(line)

        if current_header is not None:
            sequence = "".join(current_sequence_parts)
            fasta_records.append((current_header, sequence))

    return fasta_records


def write_oneline_fasta(
    output_fasta_path: str, fasta_records: list[tuple[str, str]]
) -> None:
    """
    Writes FASTA records in oneline format: each header is followed by a single-line sequence.
    """
    with open(output_fasta_path, "w") as output_file:
        for header, sequence in fasta_records:
            output_file.write(f"{header}\n{sequence}\n")


def convert_multiline_fasta_to_oneline(
    input_fasta_path: str, output_fasta_path: str = None
) -> None:
    """
    Reads a multiline FASTA file and writes one line FASTA file.
    If output_fasta_path is not provided, it appends '_oneline' to the input file name.
    """
    if output_fasta_path is None:
        base, ext = os.path.splitext(os.path.basename(input_fasta_path))
        output_fasta_path = os.path.join("output_files", f"{base}_oneline{ext}")

    os.makedirs("output_files", exist_ok=True)
    fasta_records = read_multiline_fasta(input_fasta_path)
    write_oneline_fasta(output_fasta_path, fasta_records)


## Parse BLAST output file
def read_blast_results(input_file_path: str) -> list[str]:
    """
    Extracts the first (top) hit description for each query section in a BLAST output file.
    """
    descriptions = []

    with open(input_file_path, "r") as blast_file:
        lines = blast_file.readlines()

    i = 0
    while i < len(lines):
        line = lines[i].strip()

        if line.startswith("Sequences producing significant alignments:"):
            # move forward, skipping irrelevant lines
            i += 1
            while i < len(lines):
                current = lines[i].strip()

                # skip empty lines and table headers
                if (
                    current == ""
                    or current.startswith("Scientific")
                    or current.startswith("Description")
                ):
                    i += 1
                    continue

                # found the first actual hit line
                description = current.split("  ")[0].strip()
                descriptions.append(description)
                break  # go to next query block

        i += 1

    return sorted(descriptions)


def write_descriptions_to_file(descriptions: list[str], output_file_path: str) -> None:
    with open(output_file_path, "w") as output_file:
        for description in descriptions:
            output_file.write(f"{description}\n")


def parse_blast_output(input_file_path: str, output_file_path: str = None) -> None:
    if output_file_path is None:
        output_file_path = os.path.join("output_files", "blast_hits_summary.txt")

    os.makedirs("output_files", exist_ok=True)
    descriptions = read_blast_results(input_file_path)
    write_descriptions_to_file(descriptions, output_file_path)


if __name__ == "__main__":
    convert_multiline_fasta_to_oneline("example_data/example_multiline_fasta.fasta")
    parse_blast_output("example_data/example_blast_results.txt")