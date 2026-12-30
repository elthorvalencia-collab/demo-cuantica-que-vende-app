# Grover 2 qubits - listo para IBM Quantum Open Plan
# (c) 2026 Hector Valencia - Demo Cuantica que Vende
# Primero simulador local. Hardware real SOLO con --hardware
# y token en variable de entorno, nunca en el codigo.
import os, sys
from qiskit import QuantumCircuit, transpile

qc = QuantumCircuit(2, 2)
qc.h([0, 1])            # superposicion: 4 llaves a la vez
qc.cz(0, 1)             # oraculo: marca la llave |11>
qc.h([0, 1]); qc.z([0, 1]); qc.cz(0, 1); qc.h([0, 1])  # difusor
qc.measure([0, 1], [0, 1])

if '--hardware' in sys.argv:
    token = os.environ['IBM_QUANTUM_TOKEN']  # caja segura
    from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
    svc = QiskitRuntimeService(channel='ibm_quantum_platform', token=token)
    backend = svc.least_busy(operational=True, simulator=False)
    job = SamplerV2(backend).run([transpile(qc, backend)], shots=256)
    print('Job enviado:', job.job_id())  # gasta segundos, no minutos
else:
    from qiskit_aer import AerSimulator
    res = AerSimulator().run(qc, shots=1024).result()
    print(res.get_counts())  # esperado: casi todo '11'
