# Shor 15 - busqueda de periodo con a=7, N=15 (r=4 -> factores 3 y 5)
# (c) 2026 Hector Valencia - Demo Cuantica que Vende
# Educativo: factoriza 15=3x5. No rompe llaves reales.
# Primero simulador local. Hardware real SOLO con --hardware
# y token en variable de entorno, nunca en el codigo.
import os, sys, math
import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import UnitaryGate, QFT

def mult_mod(a, N, potencia):
    # Permutacion |x> -> |a^potencia * x mod N> en 4 qubits (x<15)
    P = np.zeros((16, 16))
    for x in range(16):
        y = (pow(a, potencia, N) * x) % N if x < N else x
        P[y, x] = 1
    return UnitaryGate(P, label=f"U^{potencia}")

qc = QuantumCircuit(7, 3)      # 3 de conteo + 4 de trabajo
qc.h([0, 1, 2])                # superposicion de conteo
qc.x(3)                        # trabajo en |0001>
for k in range(3):             # U^(2^k) controlada por conteo k
    qc.append(mult_mod(7, 15, 2**k).control(1), [k, 3, 4, 5, 6])
qc.append(QFT(3, inverse=True, do_swaps=True), [0, 1, 2])
qc.measure([0, 1, 2], [0, 1, 2])

if '--hardware' in sys.argv:
    token = os.environ['IBM_QUANTUM_TOKEN']  # caja segura
    from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
    svc = QiskitRuntimeService(channel='ibm_quantum_platform', token=token)
    backend = svc.least_busy(operational=True, simulator=False)
    job = SamplerV2(backend).run([transpile(qc, backend)], shots=512)
    print('Job enviado:', job.job_id())  # segundos de QPU, no minutos
else:
    from qiskit_aer import AerSimulator
    counts = AerSimulator().run(qc, shots=2048).result().get_counts()
    print(counts)  # picos en fases 0, 1/4, 1/2, 3/4 -> periodo r=4
    print('Factores:', math.gcd(7**2 - 1, 15), math.gcd(7**2 + 1, 15))
