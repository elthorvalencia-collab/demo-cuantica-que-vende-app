# Laboratorio IBM Quantum — Demo Cuántica que Vende
© 2026 Héctor Valencia.

Circuitos **listos** para IBM Quantum Open Plan (gratis, 10 min cada 28 días),
La cuenta de Héctor ya está **confirmada en vivo** (plan Open, ibm_kingston e
ibm_fez de 156 qubits; saldo 9.96 de 10 min al confirmar, 2026-12-30). Aun así,
por defecto todo corre en simulador local y el hardware real solo se usa con
orden concreta de Héctor:

    python grover_2q.py     # simulador, 0 minutos
    python shor_15.py       # simulador, 0 minutos

Hardware real solo cuando Héctor lo ordene para este proyecto, con su token en variable de
entorno `IBM_QUANTUM_TOKEN` guardado en la caja segura — nunca por chat,
nunca en el código:

    IBM_QUANTUM_TOKEN=... python grover_2q.py --hardware

Orden de gasto sugerido (del más barato al más caro): Grover 2 qubits
(256 shots) → Shor 15 compilado (512 shots). Anotar job_id, backend, fecha y
resultado en bitácora; comparar contra simulador y reportar el ruido tal cual.
Honesto: son miniaturas educativas; no rompen llaves reales.
