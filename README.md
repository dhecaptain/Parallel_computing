# Parallel and Distributed File Processing System

## Overview

This project implements a parallel and distributed file processing system for analyzing text datasets. The system demonstrates various parallel programming techniques including shared-memory parallelism using Python's multiprocessing module and simulated distributed execution with inter-process communication. It includes basic fault tolerance mechanisms and comprehensive performance analysis.

## Features

- **Shared-Memory Parallelism**: Utilizes concurrent.futures with ThreadPoolExecutor for efficient multithreaded processing of multiple text files
- **Distributed Simulation**: Simulates distributed computing with process communication via queues
- **Fault Tolerance**: Implements basic error handling and recovery mechanisms
- **Performance Analysis**: Measures execution times, speedup, and efficiency with visualization
- **Word Counting**: Processes text files to count word frequencies
- **Modular Design**: Clean, well-documented code with separation of concerns

## Project Structure

```
parallel_project/
├── src/
│   ├── data_processor.py      # Core data processing functions
│   ├── parallel_processor.py  # Shared-memory parallel implementation
│   ├── distributed_simulator.py # Distributed execution simulation
│   ├── performance_analyzer.py  # Performance measurement and visualization
│   └── main.py                 # Main integration script
├── data/
│   ├── file1.txt              # Sample text file 1
│   ├── file2.txt              # Sample text file 2
│   └── file3.txt              # Sample text file 3
├── tests/
│   └── test_parallel.py       # Unit tests
├── docs/
│   └── (project documentation)
├── requirements.txt           # Python dependencies
├── .gitignore                # Git ignore file
└── README.md                 # This file
```

## Installation

1. Ensure Python 3.7+ is installed on your system
2. Clone or download this repository
3. Install required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Running the Main Program

Navigate to the `src/` directory and run:

```bash
cd src
python main.py
```

This will:
- Process all text files in the `data/` directory
- Run sequential, parallel, and distributed processing methods
- Display performance metrics and top word counts
- Generate a performance comparison plot saved as `performance.png`

### Running Tests

From the `src/` directory:

```bash
python -m unittest discover ../tests
```

## Dataset

The system processes text files located in the `data/` directory. Sample files are provided:
- `file1.txt`: Basic text content
- `file2.txt`: Additional sample text
- `file3.txt`: More content for demonstration

You can add your own text files to the `data/` directory for processing.

## Weekly Progress Summary

### Week 1: Analysis & Design
- Analyzed project requirements and selected word counting as the processing task
- Designed modular architecture with separate components for data processing, parallelism, and analysis
- Created task decomposition diagram and data flow design
- Selected Python multiprocessing for shared-memory implementation

### Week 2: Shared-Memory Implementation
- Implemented parallel word counting using `multiprocessing.Pool`
- Added sequential processing for baseline comparison
- Integrated basic performance measurement
- Optimized process count based on CPU cores

### Week 3: Distributed Simulation
- Simulated distributed execution using multiple processes
- Implemented inter-process communication via `multiprocessing.Queue`
- Added basic fault tolerance with error handling and retry mechanisms
- Handled data aggregation from multiple simulated nodes

### Week 4: Integration & Acceleration
- Integrated all components into a cohesive system
- Enhanced performance analysis with speedup and efficiency calculations
- Added visualization using matplotlib
- Prepared final report and documentation

## Performance Metrics

The system measures:
- **Execution Time**: Time taken for each processing method
- **Speedup**: Ratio of sequential to parallel execution time
- **Efficiency**: Speedup divided by number of processes

## Technologies Used

- **Python 3**: Primary programming language
- **Concurrent.futures**: For multithreaded parallelism
- **Multiprocessing**: For distributed simulation
- **Matplotlib**: For performance visualization
- **Collections.Counter**: For efficient word counting
- **Regular Expressions**: For text tokenization

## Design Decisions

- **Language Choice**: Python was selected for its simplicity, rich standard library, and ease of multithreading implementation
- **Parallelism Model**: ThreadPoolExecutor for shared-memory to handle I/O-bound aspects of file reading; multiprocessing for distributed simulation to demonstrate process communication
- **Fault Tolerance**: Simple retry mechanism for failed processes in distributed simulation
- **Modularity**: Code organized into logical modules for maintainability and testing

## Future Enhancements

- Implement actual distributed computing with network communication
- Add more sophisticated fault tolerance (e.g., checkpoint/restart)
- Support for additional data processing tasks beyond word counting
- Integration with GPU acceleration for intensive computations
- Web-based interface for result visualization

## Contributing

This project follows standard Python development practices. Ensure all changes include appropriate tests and documentation updates.

## License

This project is developed as part of the COMP 412 course assignment.