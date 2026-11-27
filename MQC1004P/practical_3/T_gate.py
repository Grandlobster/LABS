from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector
import matplotlib.pyplot as plt

qc = QuantumCircuit(1)

initial_state = Statevector.from_instruction(qc)
qc.h(0)
qc.t(0)
final_state = Statevector.from_instruction(qc)

print("Initial State:", initial_state)
print("Final State:", final_state)

fig = plot_bloch_multivector(initial_state)
plt.show()

fig = plot_bloch_multivector(final_state)
plt.show()
