# main.py

from bio_modules.fastq_tools import filter_fastq_generator

def main():
    filter_fastq_generator(
        input_fastq="example_data/example_fastq.fastq",
        output_fastq="filtered_using_generator_example_fastq.fastq",
        gc_bounds=(40, 60),
        length_bounds=(20, 150),
        quality_threshold=30,
    )

if __name__ == "__main__":
    main()
