"""
Main Module

This is the main entry point for the Parallel and Distributed File Processing System.
It integrates shared-memory parallelism, distributed simulation, and performance analysis.
"""

import os
import glob
from parallel_processor import parallel_word_count, sequential_word_count
from distributed_simulator import distributed_word_count
from performance_analyzer import plot_performance, calculate_speedup, calculate_efficiency


def main():
    """
    Main function to run the system.
    """
    # Get data files
    data_dir = os.path.join(os.path.dirname(__file__), '..', 'data')
    file_paths = glob.glob(os.path.join(data_dir, '*.txt'))

    if not file_paths:
        print("No text files found in data directory.")
        return

    print(f"Processing {len(file_paths)} files: {file_paths}")

    # Sequential processing
    print("\n--- Sequential Processing ---")
    seq_counts, seq_time = sequential_word_count(file_paths)

    # Parallel processing (shared memory)
    print("\n--- Parallel Processing (Shared Memory) ---")
    par_counts, par_time = parallel_word_count(file_paths)

    # Distributed simulation
    print("\n--- Distributed Simulation ---")
    dist_counts, dist_time = distributed_word_count(file_paths)

    # Verify results are consistent
    if seq_counts == par_counts == dist_counts:
        print("All methods produced consistent results.")
    else:
        print("Warning: Results differ between methods.")

    # Performance analysis
    print("\n--- Performance Analysis ---")
    times = [seq_time, par_time, dist_time]
    labels = ['Sequential', 'Parallel', 'Distributed']
    plot_performance(times, labels)

    speedup_par = calculate_speedup(seq_time, par_time)
    efficiency_par = calculate_efficiency(speedup_par, os.cpu_count())

    speedup_dist = calculate_speedup(seq_time, dist_time)
    efficiency_dist = calculate_efficiency(speedup_dist, len(file_paths))

    print(f"Parallel Speedup: {speedup_par:.2f}, Efficiency: {efficiency_par:.2f}")
    print(f"Distributed Speedup: {speedup_dist:.2f}, Efficiency: {efficiency_dist:.2f}")

    # Display top words
    print("\n--- Top 10 Words ---")
    sorted_words = sorted(seq_counts.items(), key=lambda x: x[1], reverse=True)
    for word, count in sorted_words[:10]:
        print(f"{word}: {count}")


if __name__ == "__main__":
    main()