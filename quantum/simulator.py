"""
Quantum circuit generation and local simulation module using Qiskit Aer.
"""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator


def run_superposition(shots: int = 1024) -> dict[str, int]:
    """
    Superposition Circuit:
    q0 -- H -- M

    Puts 1 qubit into state (|0> + |1>)/sqrt(2), then measures.
    Expectation: ~50% '0', ~50% '1'
    """
    qc = QuantumCircuit(1, 1)
    qc.h(0)
    qc.measure(0, 0)

    simulator = AerSimulator()
    result = simulator.run(qc, shots=shots).result()
    counts = result.get_counts()

    return {"0": counts.get("0", 0), "1": counts.get("1", 0)}


def run_entanglement(shots: int = 1024) -> dict[str, int]:
    """
    Entanglement (Bell State |Phi+>) Circuit:
    q0 -- H -- . -- M
               |
    q1 ------- X -- M

    Puts q0 in superposition, then CNOT(q0, q1) entangles them.
    Expectation: ~50% '00', ~50% '11', ~0% '01' / '10'
    """
    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])

    simulator = AerSimulator()
    result = simulator.run(qc, shots=shots).result()
    counts = result.get_counts()

    return {
        "00": counts.get("00", 0),
        "01": counts.get("01", 0),
        "10": counts.get("10", 0),
        "11": counts.get("11", 0),
    }


def run_interference_without_phase(shots: int = 1024) -> dict[str, int]:
    """
    Case 1: Interference Circuit Without Phase Change
    q0 -- H -- H -- M

    Two Hadamard gates cause constructive interference for |0> and destructive interference for |1>.
    Expectation: ~100% '0', ~0% '1'
    """
    qc = QuantumCircuit(1, 1)
    qc.h(0)
    qc.h(0)
    qc.measure(0, 0)

    simulator = AerSimulator()
    result = simulator.run(qc, shots=shots).result()
    counts = result.get_counts()

    return {"0": counts.get("0", 0), "1": counts.get("1", 0)}


def run_interference_with_phase(shots: int = 1024) -> dict[str, int]:
    """
    Case 2: Interference Circuit With Phase Change
    q0 -- H -- Z -- H -- M

    Z gate flips the phase of |1> by 180 degrees (pi).
    The final Hadamard causes destructive interference for |0> and constructive interference for |1>.
    Expectation: ~0% '0', ~100% '1'
    """
    qc = QuantumCircuit(1, 1)
    qc.h(0)
    qc.z(0)
    qc.h(0)
    qc.measure(0, 0)

    simulator = AerSimulator()
    result = simulator.run(qc, shots=shots).result()
    counts = result.get_counts()

    return {"0": counts.get("0", 0), "1": counts.get("1", 0)}


def run_interference(shots: int = 1024) -> dict[str, int]:
    """Legacy alias mapping to run_interference_without_phase."""
    return run_interference_without_phase(shots)

