from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

qc = QuantumCircuit(2)

qc.h(0)
qc.cx(0, 1)

print("Bell State Circuit:")
print(qc.draw())

state = Statevector.from_instruction(qc)

print("Final Statevector:", state)
print("Measurement Probabilities:", state.probabilities_dict())
