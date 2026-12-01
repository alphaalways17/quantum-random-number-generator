# Quantum Random Number Generator (QRNG) with Noise Analysis
## Overview
This project implements a Quantum Random Number Generator using Qiskit.
It uses quantum superposition and measurement to generate random binary outcomes, which are converted into decimal numbers.
The project also investigates how depolarizing noise affects quantum circuit measurements.
## Objectives
- Generate random numbers using quantum superposition.
- Study the probability distribution of measurement outcomes.
- Simulate depolarizing noise in quantum circuits.
- Compare ideal and noisy simulation results.
## Project Structure
```text
quantum-random-number-generator/
├── README.md
├── requirements.txt
└── qrng/
    ├── circuit.py
    └── runner.py
```
## Installation
Clone the repository:
```bash
git clone https://github.com/alphaalways17/quantum-random-number-generator.git
cd quantum-random-number-generator
```
Install dependencies:

```bash
pip install -r requirements.txt
```
## Usage
Generate random numbers with three qubits and 1000 measurements:
```python
from qrng.runner import run_qrng
result = run_qrng(num_outcomes=8, shots=1000)
print("Random number counts:", result)
```
The output contains decimal outcomes from 0 to 7 and their corresponding frequencies.
## Noise Analysis
### Ideal vs Noisy QRNG Comparison

![QRNG Noise Comparison](qrng/qrng_noise_comparison.png)
The project uses a depolarizing noise model to investigate the effect of noise on Hadamard gates.
Example:
```python
from qrng.runner import run_qrng

ideal_result = run_qrng(num_outcomes=8, shots=5000)
noisy_result = run_qrng(num_outcomes=8,shots=5000,noise_probability=0.10)

print("Ideal results:", ideal_result)
print("Noisy results:", noisy_result)
```
The noise probability controls the strength of the simulated depolarizing error.
## Results and Observations
- Hadamard gates create superposition states with theoretically equal measurement probabilities.
- Repeated measurements help examine the distribution of generated numbers.
- Depolarizing noise introduces errors into quantum operations.
- The effect of noise can be studied by comparing ideal and noisy simulations.
## Tools and Technologies
- Python
- Qiskit
- Qiskit Aer
- NumPy
- Matplotlib
## Conclusion
This project demonstrates quantum random number generation through superposition and measurement. It also provides a simulation-based study of how depolarizing noise affects quantum circuits.
## Future Scopes
- Explore different quantum noise models.
- Implement error mitigation techniques.
- Compare simulated results with real quantum hardware.
