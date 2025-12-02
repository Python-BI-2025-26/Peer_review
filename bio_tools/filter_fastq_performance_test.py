import sys
import os
import time
import tracemalloc
import logging

from bio_modules.fastq_tools import filter_fastq, filter_fastq_generator

# Configure logging to save performance test results
logging.basicConfig(
    filename='logs/comparing_filter_fastq_log.txt', 
    level=logging.INFO, 
    format='%(message)s'
)

def compare_fastq_filters():
    # Performance test for dictionary-based filtering
    tracemalloc.start()
    start = time.perf_counter()
    filter_fastq(
        input_fastq="example_data/example_fastq.fastq",
        output_fastq="test_filtered_using_dict_example_fastq.fastq",
        gc_bounds=(40, 60),
        length_bounds=(20, 150),
        quality_threshold=30,
    )
    current, peak = tracemalloc.get_traced_memory()
    end = time.perf_counter()
    tracemalloc.stop()
    
    # Log dictionary-based filter performance
    log_message = f"filter_fastq — Time: {end - start:.4f} sec, Peak memory: {peak / 1024:.2f} KB"
    print(log_message)
    logging.info(log_message)

    # Performance test for generator-based filtering
    tracemalloc.start()
    start = time.perf_counter()
    filter_fastq_generator(
        input_fastq="example_data/example_fastq.fastq",
        output_fastq="test_filtered_using_generator_example_fastq.fastq",
        gc_bounds=(40, 60),
        length_bounds=(20, 150),
        quality_threshold=30,
    )
    current, peak = tracemalloc.get_traced_memory()
    end = time.perf_counter()
    tracemalloc.stop()
    
    # Log generator-based filter performance
    log_message = f"filter_fastq_generator — Time: {end - start:.4f} sec, Peak memory: {peak / 1024:.2f} KB"
    print(log_message)
    logging.info(log_message)

    # Compare number of filtered reads
    for path in [
        "output_files/filtered/test_filtered_using_dict_example_fastq.fastq",
        "output_files/filtered/test_filtered_using_generator_example_fastq.fastq",
    ]:
        with open(path) as f:
            num_reads = sum(1 for _ in f) // 4
        log_message = f"{path}: {num_reads} reads"
        print(log_message)
        logging.info(log_message)

if __name__ == "__main__":
    compare_fastq_filters()