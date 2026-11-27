from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, DensityMatrix
def generate_bell_state(state_type):
    qc = QuantumCircuit(2)

    qc.h(0)
    qc.cx(0, 1)

    if state_type == "Phi-":
        qc.z(0)

    elif state_type == "Psi+":
        qc.x(1)

    elif state_type == "Psi-":
        qc.x(1)
        qc.z(0)
    state = Statevector.from_instruction(qc)
    density_mat = DensityMatrix(state)

    print("\nBell State:", state_type)
    print("\nQuantum Circuit:")
    print(qc.draw())

    print("\nStatevector:")
    print(state)

    print("\nMeasurement Probabilities:")
    print(state.probabilities_dict())

    print("\nDensity Matrix:")
    print(density_mat.data)

    print("\nDiagonal Population Probabilities:")
    print(density_mat.probabilities())

    return state, density_mat
generate_bell_state("Phi+")
generate_bell_state("Phi-")
generate_bell_state("Psi+")
generate_bell_state("Psi-")
