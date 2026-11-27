
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import DensityMatrix, Kraus, state_fidelity, purity, entropy

# Define Identity and Pauli matrices
I = np.array([[1, 0], [0, 1]], dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)

# Bit Flip Channel
def bit_flip_channel(p: float) -> Kraus:
    """E(rho) = (1-p)rho + p XrhoX"""
    E0 = np.sqrt(1-p) * I
    E1 = np.sqrt(p) * X
    return Kraus([E0, E1])

# Phase Flip Channel
def phase_flip_channel(p: float) -> Kraus:
    """E(rho) = (1-p)rho + p ZrhoZ"""
    E0 = np.sqrt(1-p) * I
    E1 = np.sqrt(p) * Z
    return Kraus([E0, E1])

# Amplitude Damping Channel
def amplitude_damping_channel(gamma: float) -> Kraus:
    """E(rho) = E0 rho E0† + E1 rho E1†"""
    E0 = np.array([[1, 0], [0, np.sqrt(1-gamma)]], dtype=complex)
    E1 = np.array([[0, np.sqrt(gamma)], [0, 0]], dtype=complex)
    return Kraus([E0, E1])

# Create initial quantum state
qc = QuantumCircuit(1)
qc.h(0)
rho0 = DensityMatrix.from_instruction(qc)

channels = {
    "Bit Flip": bit_flip_channel,
    "Phase Flip": phase_flip_channel,
    "Amplitude Damping": amplitude_damping_channel
}

noise_levels = [0.0, 0.25, 0.5, 0.75, 1.0]

for name, channel_function in channels.items():
    print("\n", name, "CHANNEL")

    for p in noise_levels:
        rho_final = rho0.evolve(channel_function(p))

        print("\nNoise Level:", p)
        print("Density Matrix:\n", np.round(rho_final.data, 4))
        print("Fidelity:", round(state_fidelity(rho0, rho_final).real, 4))
        print("Purity:", round(purity(rho_final).real, 4))
        print("Von Neumann Entropy:", round(entropy(rho_final, base=2).real, 4))
