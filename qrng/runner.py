from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error
from .circuit import create_qrng_circuit
import math
def run_qrng(num_outcomes=8, shots=100, noise_probability=0.0):
    """
    Generate quantum random numbers.

    num_outcomes: Number of possible outcomes (must be a power of 2).
    shots: Number of measurements.
    noise_probability: Depolarizing noise probability (0 to 1).
    """

    if num_outcomes < 2 or (num_outcomes & (num_outcomes - 1)) != 0:
        raise ValueError("num_outcomes must be a power of 2.")

    if shots < 1:
        raise ValueError("shots must be at least 1.")

    if not 0 <= noise_probability <= 1:
        raise ValueError("noise_probability must be between 0 and 1.")

    num_qubits = int(math.log2(num_outcomes))
    circuit = create_qrng_circuit(num_qubits)

    # Configure simulator
    if noise_probability > 0:
        noise_model = NoiseModel()
        error = depolarizing_error(noise_probability, 1)
        noise_model.add_all_qubit_quantum_error(error, ["h"])
        simulator = AerSimulator(noise_model=noise_model)
    else:
        simulator = AerSimulator()

    result = simulator.run(circuit, shots=shots).result()
    counts = result.get_counts()

    # Convert binary outcomes into decimal numbers
    decimal_counts = {
        int(binary, 2): frequency
        for binary, frequency in counts.items()
    }

    return decimal_counts
