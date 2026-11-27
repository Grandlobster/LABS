from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

qc = QuantumCircuit(2)

qc.x(0)
qc.swap(0, 1)

print("SWAP Gate Circuit:")
print(qc.draw())

state = Statevector.from_instruction(qc)

print("Final Statevector:", state)
print("Measurement Probabilities:", state.probabilities_dict())
