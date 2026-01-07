"""
Parallel Processor Module

This module implements shared-memory parallelism using Python's concurrent.futures for multithreading.
It processes multiple files in parallel to count words.
"""

import time
import concurrent.futures
from data_processor import process_file, process_text, merge_word_counts


def read_file(file_path):
    """
    Read the content of a file.

    Args:
        file_path (str): Path to the file.

    Returns:
        str: File content.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except Exception as e:
        print(f"Error reading file {file_path}: {e}")
        return ""


def parallel_word_count(file_paths, num_processes=None):
    """
    Perform parallel word count on multiple files.

    Args:
        file_paths (list of str): List of file paths to process.
        num_processes (int, optional): Number of threads to use. Defaults to CPU count.

    Returns:
        dict: Total word counts across all files.
    """
    if num_processes is None:
        num_processes = min(len(file_paths), 4)  # Limit to 4 or number of files

    start_time = time.time()

    # Read and process in parallel using threads
    with concurrent.futures.ThreadPoolExecutor(max_workers=num_processes) as executor:
        results = list(executor.map(process_file, file_paths))

    total_counts = merge_word_counts(results)

    end_time = time.time()
    execution_time = end_time - start_time

    print(f"Parallel processing completed in {execution_time:.4f} seconds using {num_processes} threads.")

    return total_counts, execution_time


def sequential_word_count(file_paths):
    """
    Perform sequential word count for comparison.

    Args:
        file_paths (list of str): List of file paths to process.

    Returns:
        dict: Total word counts across all files.
    """
    start_time = time.time()

    texts = [read_file(fp) for fp in file_paths]
    results = [process_text(text) for text in texts]
    total_counts = merge_word_counts(results)

    end_time = time.time()
    execution_time = end_time - start_time

    print(f"Sequential processing completed in {execution_time:.4f} seconds.")

    return total_counts, execution_time