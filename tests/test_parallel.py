"""
Test Module

Unit tests for the parallel processing system.
"""

import unittest
import os
import sys

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from data_processor import process_file, merge_word_counts
from parallel_processor import parallel_word_count, sequential_word_count


class TestDataProcessor(unittest.TestCase):
    def test_process_file(self):
        # Test with existing file
        file_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'file1.txt')
        counts = process_file(file_path)
        self.assertIsInstance(counts, dict)
        self.assertGreater(len(counts), 0)

    def test_merge_word_counts(self):
        counts1 = {'hello': 1, 'world': 2}
        counts2 = {'hello': 3, 'python': 1}
        merged = merge_word_counts([counts1, counts2])
        self.assertEqual(merged['hello'], 4)
        self.assertEqual(merged['world'], 2)
        self.assertEqual(merged['python'], 1)


class TestParallelProcessor(unittest.TestCase):
    def setUp(self):
        self.file_paths = [
            os.path.join(os.path.dirname(__file__), '..', 'data', 'file1.txt'),
            os.path.join(os.path.dirname(__file__), '..', 'data', 'file2.txt')
        ]

    def test_parallel_word_count(self):
        counts, time_taken = parallel_word_count(self.file_paths, num_processes=2)
        self.assertIsInstance(counts, dict)
        self.assertGreater(time_taken, 0)

    def test_sequential_word_count(self):
        counts, time_taken = sequential_word_count(self.file_paths)
        self.assertIsInstance(counts, dict)
        self.assertGreater(time_taken, 0)


if __name__ == '__main__':
    unittest.main()