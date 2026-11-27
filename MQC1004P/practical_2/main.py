from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_bloch_multivector
import matplotlib.pyplot as plt

simulator = AerSimulator()

qc = QuantumCircuit(1)
qc.x(0)

print("Pauli-X Gate")
print(qc.draw())
state = Statevector.from_instruction(qc)
print("Final State:", state)
plot_bloch_multivector(state)
plt.savefig("Pauli_X.png")
plt.show()

qc_measure = qc.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Counts:", result.get_counts())


qc = QuantumCircuit(1)
qc.y(0)

print("Pauli-Y Gate")
print(qc.draw())
state = Statevector.from_instruction(qc)
print("Final State:", state)
plot_bloch_multivector(state)
plt.savefig("Pauli_Y.png")
plt.show()

qc_measure = qc.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Counts:", result.get_counts())


qc = QuantumCircuit(1)
qc.z(0)

print("Pauli-Z Gate")
print(qc.draw())
state = Statevector.from_instruction(qc)
print("Final State:", state)
plot_bloch_multivector(state)
plt.savefig("Pauli_Z.png")
plt.show()

qc_measure = qc.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Counts:", result.get_counts())


qc = QuantumCircuit(1)
qc.h(0)

print("Hadamard Gate")
print(qc.draw())
state = Statevector.from_instruction(qc)
print("Final State:", state)
plot_bloch_multivector(state)
plt.savefig("Hadamard.png")
plt.show()

qc_measure = qc.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Counts:", result.get_counts())


qc = QuantumCircuit(1)
qc.s(0)

print("S Gate")
print(qc.draw())
state = Statevector.from_instruction(qc)
print("Final State:", state)
plot_bloch_multivector(state)
plt.savefig("S_Gate.png")
plt.show()

qc_measure = qc.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Counts:", result.get_counts())


qc = QuantumCircuit(1)
qc.t(0)

print("T Gate")
print(qc.draw())
state = Statevector.from_instruction(qc)
print("Final State:", state)
plot_bloch_multivector(state)
plt.savefig("T_Gate.png")
plt.show()


qc_measure = qc.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Counts:", result.get_counts())


qc = QuantumCircuit(1)
qc.h(0)
qc.x(0)

print("X on |+>")
state = Statevector.from_instruction(qc)
print("Final State:", state)
plot_bloch_multivector(state)
plt.savefig("X_on_plus.png")
plt.show()

qc_measure = qc.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Counts:", result.get_counts())


qc = QuantumCircuit(1)
qc.h(0)
qc.y(0)

print("Y on |+>")
state = Statevector.from_instruction(qc)
print("Final State:", state)
plot_bloch_multivector(state)
plt.savefig("Y_on_plus.png")
plt.show()

qc_measure = qc.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Counts:", result.get_counts())


qc = QuantumCircuit(1)
qc.h(0)
qc.z(0)

print("Z on |+>")
state = Statevector.from_instruction(qc)
print("Final State:", state)
plot_bloch_multivector(state)
plt.savefig("Z_on_plus.png")
plt.show()

qc_measure = qc.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Counts:", result.get_counts())


qc = QuantumCircuit(1)
qc.h(0)
qc.h(0)

print("H on |+>")
state = Statevector.from_instruction(qc)
print("Final State:", state)
plot_bloch_multivector(state)
plt.savefig("H_on_plus.png")
plt.show()

qc_measure = qc.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Counts:", result.get_counts())


qc = QuantumCircuit(1)
qc.h(0)
qc.s(0)

print("S on |+>")
state = Statevector.from_instruction(qc)
print("Final State:", state)
plot_bloch_multivector(state)
plt.savefig("S_on_plus.png")
plt.show()

qc_measure = qc.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Counts:", result.get_counts())


qc = QuantumCircuit(1)
qc.h(0)
qc.t(0)

print("T on |+>")
state = Statevector.from_instruction(qc)
print("Final State:", state)
plot_bloch_multivector(state)
plt.savefig("T_on_plus.png")
plt.show()

qc_measure = qc.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Counts:", result.get_counts())
