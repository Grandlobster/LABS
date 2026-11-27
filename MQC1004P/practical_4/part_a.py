from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

qc = QuantumCircuit(2)

qc.x(0)
qc.cx(0, 1)

print("CNOT Gate Circuit:")
print(qc.draw())

state = Statevector.from_instruction(qc)

print("Final Statevector:", state)
print("Measurement Probabilities:", state.probabilities_dict())
