"""
Data Processor Module

This module contains functions for processing text data, such as word counting.
"""

import re
from collections import Counter


def process_text(text):
    """
    Process text to count words.

    Args:
        text (str): The text content.

    Returns:
        dict: A dictionary with word counts.
    """
    try:
        words = re.findall(r'\b\w+\b', text.lower())
        return dict(Counter(words))
    except Exception as e:
        print(f"Error processing text: {e}")
        return {}


def process_file(file_path):
    """
    Process a single file to count words.

    Args:
        file_path (str): Path to the text file.

    Returns:
        dict: A dictionary with word counts.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            text = file.read()
            return process_text(text)
    except FileNotFoundError:
        print(f"File {file_path} not found.")
        return {}
    except Exception as e:
        print(f"Error processing file {file_path}: {e}")
        return {}


def merge_word_counts(counts_list):
    """
    Merge multiple word count dictionaries.

    Args:
        counts_list (list of dict): List of word count dictionaries.

    Returns:
        dict: Merged word count dictionary.
    """
    total_counts = Counter()
    for counts in counts_list:
        total_counts.update(counts)
    return dict(total_counts)