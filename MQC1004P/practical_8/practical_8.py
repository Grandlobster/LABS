
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import DensityMatrix, Kraus
from qiskit.quantum_info import state_fidelity, purity, entropy

# Step 1: Define basic quantum gates
I = np.array([[1, 0], [0, 1]], dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)


# Step 2: Create Bit Flip Channel
def bit_flip(p):
    E0 = np.sqrt(1-p) * I
    E1 = np.sqrt(p) * X
    return Kraus([E0, E1])


# Step 3: Create Phase Flip Channel
def phase_flip(p):
    E0 = np.sqrt(1-p) * I
    E1 = np.sqrt(p) * Z
    return Kraus([E0, E1])


# Step 4: Create Amplitude Damping Channel
def amplitude_damping(p):
    E0 = np.array([[1, 0], [0, np.sqrt(1-p)]], dtype=complex)
    E1 = np.array([[0, np.sqrt(p)], [0, 0]], dtype=complex)
    return Kraus([E0, E1])


# Step 5: Prepare initial quantum state
qc = QuantumCircuit(1)
qc.h(0)

initial_state = DensityMatrix.from_instruction(qc)


# Step 6: Store all noise channels
channels = {
    "Bit Flip": bit_flip,
    "Phase Flip": phase_flip,
    "Amplitude Damping": amplitude_damping
}

# Step 7: Different noise probabilities
noise_levels = [0, 0.25, 0.5, 0.75, 1]


# Step 8: Apply noise and calculate results
for name, channel in channels.items():

    print("\n", name, "CHANNEL")

    for p in noise_levels:

        final_state = initial_state.evolve(channel(p))

        print("\nNoise Level:", p)
        print("Density Matrix:\n", np.round(final_state.data, 4))

        print("Fidelity:",
              round(state_fidelity(initial_state, final_state).real, 4))

        print("Purity:",
              round(purity(final_state).real, 4))

        print("Entropy:",
              round(entropy(final_state, base=2).real, 4))
