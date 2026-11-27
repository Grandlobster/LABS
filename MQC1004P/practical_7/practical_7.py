from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, DensityMatrix, partial_trace, schmidt_decomposition, entropy, purity
import numpy as np
def analyze_state(name, qc):
    sv = Statevector.from_instruction(qc)
    rho_AB = DensityMatrix(sv)

    decomposition = schmidt_decomposition(sv, qargs=[0])
    coefficients = [abs(term[0]) for term in decomposition]
    schmidt_rank = sum(c > 1e-10 for c in coefficients)

    rho_A = partial_trace(rho_AB, qargs=[1])

    subsystem_purity = purity(rho_A).real
    entanglement_entropy = entropy(rho_A, base=2)

    print("\n", name)
    print("\nQuantum Circuit:")
    print(qc.draw())

    print("\nStatevector:")
    print(sv)

    print("\nSchmidt Coefficients:")
    print(np.round(coefficients, 6))

    print("Schmidt Rank:", schmidt_rank)

    print("\nReduced Density Matrix:")
    print(np.round(rho_A.data, 6))

    print("Subsystem Purity:", round(subsystem_purity, 6))
    print("Entanglement Entropy:", round(entanglement_entropy, 6), "ebits")
qc_bell = QuantumCircuit(2)
qc_bell.h(0)
qc_bell.cx(0, 1)
analyze_state("Maximally Entangled Bell State", qc_bell)
qc_product = QuantumCircuit(2)
qc_product.h(0)
analyze_state("Separable Product State", qc_product)
