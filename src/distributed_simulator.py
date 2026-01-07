"""
Distributed Simulator Module

This module simulates distributed execution using multiple processes.
Processes communicate via queues to aggregate results.
Includes basic fault tolerance by handling process failures.
"""

import time
import multiprocessing as mp
import random
from data_processor import process_file, merge_word_counts


def worker_process(file_path, result_queue, process_id):
    """
    Worker process that processes a file and sends result to queue.

    Args:
        file_path (str): Path to the file to process.
        result_queue (mp.Queue): Queue to send results.
        process_id (int): ID of the process.
    """
    try:
        # Simulate potential failure
        if random.random() < 0.1:  # 10% chance of failure
            raise Exception(f"Simulated failure in process {process_id}")

        counts = process_file(file_path)
        result_queue.put((process_id, counts))
        print(f"Process {process_id} completed processing {file_path}")
    except Exception as e:
        print(f"Process {process_id} failed: {e}")
        result_queue.put((process_id, None))  # Send failure signal


def distributed_word_count(file_paths, num_processes=None):
    """
    Simulate distributed word count with fault tolerance.

    Args:
        file_paths (list of str): List of file paths.
        num_processes (int, optional): Number of processes.

    Returns:
        dict: Total word counts.
    """
    if num_processes is None:
        num_processes = min(len(file_paths), mp.cpu_count())

    start_time = time.time()

    result_queue = mp.Queue()
    processes = []

    # Start worker processes
    for i, file_path in enumerate(file_paths):
        p = mp.Process(target=worker_process, args=(file_path, result_queue, i))
        processes.append(p)
        p.start()

    # Collect results
    results = []
    for _ in range(len(file_paths)):
        process_id, counts = result_queue.get()
        if counts is not None:
            results.append(counts)
        else:
            print(f"Retrying failed process {process_id}")
            # Simple retry: reprocess the file sequentially
            failed_file = file_paths[process_id]
            counts = process_file(failed_file)
            results.append(counts)

    # Wait for all processes
    for p in processes:
        p.join()

    total_counts = merge_word_counts(results)

    end_time = time.time()
    execution_time = end_time - start_time

    print(f"Distributed simulation completed in {execution_time:.4f} seconds.")

    return total_counts, execution_time