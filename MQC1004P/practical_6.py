from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector
qc=QuantumCircuit(2)
print("Initial State:")
state1 = Statevector.from_instruction(qc)
print(state1)
# |0>
#CNOT GATE
qc.x(0)
qc.cx(0,1)
#Diplay the circuit
print("Quantum Circuit:")
print(qc.draw())
state2 = Statevector.from_instruction(qc)
print("Total Quantum State:",state2)
