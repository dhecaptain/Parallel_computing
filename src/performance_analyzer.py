"""
Performance Analyzer Module

This module analyzes and visualizes performance metrics.
"""

import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import time


def measure_performance(func, *args, **kwargs):
    """
    Measure execution time of a function.

    Args:
        func: Function to measure.
        *args: Arguments for the function.
        **kwargs: Keyword arguments.

    Returns:
        tuple: (result, execution_time)
    """
    start_time = time.time()
    result = func(*args, **kwargs)
    end_time = time.time()
    execution_time = end_time - start_time
    return result, execution_time


def plot_performance(times, labels, title="Performance Comparison"):
    """
    Plot performance comparison.

    Args:
        times (list of float): Execution times.
        labels (list of str): Labels for the bars.
        title (str): Title of the plot.
    """
    plt.figure(figsize=(10, 6))
    bars = plt.bar(labels, times, color=['blue', 'green', 'red'])
    plt.xlabel('Method')
    plt.ylabel('Execution Time (seconds)')
    plt.title(title)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    
    # Add value labels on bars
    for bar, time in zip(bars, times):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01, 
                 f'{time:.4f}s', ha='center', va='bottom', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('performance.png', dpi=150)
    print("Performance plot saved as performance.png")


def calculate_speedup(sequential_time, parallel_time):
    """
    Calculate speedup.

    Args:
        sequential_time (float): Sequential execution time.
        parallel_time (float): Parallel execution time.

    Returns:
        float: Speedup factor.
    """
    if parallel_time == 0:
        return float('inf')
    return sequential_time / parallel_time


def calculate_efficiency(speedup, num_processes):
    """
    Calculate efficiency.

    Args:
        speedup (float): Speedup factor.
        num_processes (int): Number of processes.

    Returns:
        float: Efficiency.
    """
    return speedup / num_processes