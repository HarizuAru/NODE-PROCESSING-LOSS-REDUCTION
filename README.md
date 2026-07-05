# Network Emulation Prototype for Middlebox Latency

This project provides a Python-based network emulation prototype to investigate processing latency across various network middleboxes using a Box-Behnken Design. The goal is to evaluate Exact Node Processing Delay and Maximum Throughput Capacity across different configurations.

## Experimental Factors
The simulation iterates through the following variables using a Box-Behnken matrix:
- **Factor 1: Middlebox Operation Type**: NAT (-1), Stateful Firewall (0), IPsec VPN (1)
- **Factor 2: Encryption Cipher Strength**: None (-1), AES-128 (0), AES-256 (1)
- **Factor 3: Packet Size**: 64 Bytes (-1), 512 Bytes (0), 1500 Bytes (1)

## Simulation Logic
- **Processing Delay (Microseconds)**: This is calculated based on the base delay of the Middlebox Operation Type and additional time required for Encryption depending on Cipher Strength and Packet Size.
- **Throughput Capacity (Mbps)**: Calculated using `Packet Size / Processing Delay`.
- **Overhead Penalty**: A specific mathematical penalty is added when heavy encryption (AES-256) is applied to small packet sizes (64 Bytes) to represent continuous cryptographic initiation overhead per packet.

## Setup and Requirements
The script uses standard Python `pandas` to format and export the results.
1. Ensure Python 3.x is installed.
2. Install `pandas` if not already available:
   ```bash
   pip install pandas
   ```

## Running the Simulation
Run the python script from your terminal:
```bash
python middlebox_sim.py
```
This will automatically execute the 15 experimental runs defined by the Box-Behnken design and export the data.

## Output
The results are saved to `middlebox_latency_results.csv` in the same directory.
This CSV contains the levels and values of factors alongside the output responses `Delay_us` and `Throughput_Mbps`, making it ready to be imported into statistics software (e.g., Minitab, Design-Expert, Python statsmodels) for Response Surface Methodology (RSM) analysis.
