from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector

qc=QuantumCircuit(2)
state1 = Statevector.from_instruction(qc)
print("Initial State |00>",state1)

# Applying Hadamard gate to qubit 0
qc.h(0)
state2=Statevector.from_instruction(qc)
print(state2)

# Applying CNOT gate with qubit 1 as target and qubit 0 as source 
qc.cx(0,1)
state3=Statevector.from_instruction(qc)
print("State after all gates applied:",state3)
print(qc.draw())

