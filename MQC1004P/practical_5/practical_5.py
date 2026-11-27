from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, Operator, partial_trace
import numpy as np

qc = QuantumCircuit(3)

qc.h(0)
qc.cx(0, 1)
qc.cz(1, 2)
qc.swap(0, 2)

print("Three-Qubit Quantum Circuit:")
print(qc.draw())

state = Statevector.from_instruction(qc)

print("\nFinal Statevector:")
print(state)

print("\nMeasurement Probabilities:")
print(state.probabilities_dict())

print("\nUnitary Matrix:")
unitary = Operator(qc)
print(np.round(unitary.data, 3))

rho_q0 = partial_trace(state, [1, 2])
rho_q1 = partial_trace(state, [0, 2])
rho_q2 = partial_trace(state, [0, 1])

print("\nReduced Density Matrix of Qubit 0:")
print(rho_q0)

print("\nReduced Density Matrix of Qubit 1:")
print(rho_q1)

print("\nReduced Density Matrix of Qubit 2:")
print(rho_q2)
