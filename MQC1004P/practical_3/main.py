from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector
import matplotlib.pyplot as plt

initial_state = Statevector.from_label("0")

def visualize_gate(name, qc):
    final_state = Statevector.from_instruction(qc)

    print("\n", name, "Gate")
    print(qc.draw())
    print("Initial State:", initial_state)
    print("Final State:", final_state)

    fig1 = plot_bloch_multivector(initial_state)
    fig1.savefig(name + "_Initial.png")
    plt.show()
    plt.close(fig1)

    fig2 = plot_bloch_multivector(final_state)
    fig2.savefig(name + "_Final.png")
    plt.show()
    plt.close(fig2)

qc = QuantumCircuit(1)
qc.x(0)
visualize_gate("Pauli_X", qc)

qc = QuantumCircuit(1)
qc.y(0)
visualize_gate("Pauli_Y", qc)

qc = QuantumCircuit(1)
qc.z(0)
visualize_gate("Pauli_Z", qc)

qc = QuantumCircuit(1)
qc.h(0)
visualize_gate("Hadamard", qc)

qc = QuantumCircuit(1)
qc.h(0)
qc.s(0)
visualize_gate("S_Gate", qc)

qc = QuantumCircuit(1)
qc.h(0)
qc.t(0)
visualize_gate("T_Gate", qc)