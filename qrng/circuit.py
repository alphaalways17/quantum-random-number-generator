from qiskit import QuantumCircuit
def create_qrng_circuit(num_qubits):
    """Create a quantum random number generator circuit."""
    qc = QuantumCircuit(num_qubits, num_qubits)

    # Put every qubit into an equal superposition
    qc.h(range(num_qubits))

    # Measure all qubits
    qc.measure(range(num_qubits), range(num_qubits))
    return qc



