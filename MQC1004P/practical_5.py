
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector

# Step 1: Initial state |0>
qc = QuantumCircuit(1)
state1 = Statevector.from_instruction(qc)

print("Initial State:")
print(state1)

# Step 2: Apply X gate
qc = QuantumCircuit(1)
qc.x(0)
state2 = Statevector.from_instruction(qc)

print("State after X gate:")
print(state2)

# Step 3: Visualize both states
fig1 = plot_bloch_multivector(state1)
fig1.suptitle("Initial State |0>")

fig2 = plot_bloch_multivector(state2)
fig2.suptitle("After X Gate |1>")

plt.show()