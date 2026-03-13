# Catálogo de Incidentes

Este documento describe los tipos de incidentes que el sistema debe detectar.

Estos incidentes están inspirados en problemas reales observados en sistemas de pagos.

---

# Retry Storm

Descripción:

Gran cantidad de reintentos generados por clientes debido a fallos temporales en el sistema.

Señales:

- retry_rate elevado
- queue_depth creciente
- transactions_per_second artificialmente alto

Impacto:

- saturación del sistema
- degradación de servicios downstream

Severidad típica:

Immediate

---

# Fraud Service Down

Descripción:

El servicio antifraude deja de responder.

Señales:

- fraud_service_latency = null

Impacto:

- riesgo financiero
- transacciones aprobadas sin validación

Severidad típica:

Critical

---

# Database Latency

Descripción:

La base de datos comienza a responder lentamente.

Señales:

- db_latency elevado
- p95_latency alto
- queue_depth creciente

Impacto:

- degradación general del sistema
- aumento de tiempos de respuesta

Severidad típica:

Immediate

---

# High p99 Latency

Descripción:

Incremento significativo en la latencia del percentil 99.

Señales:

- p99_latency_ms elevado

Impacto:

- experiencia degradada para usuarios

Severidad típica:

Preventive

---

# Traffic Surge

Descripción:

Incremento significativo del volumen de transacciones.

Señales:

- transactions_per_second elevado
- p99_latency en aumento

Impacto:

- posible saturación futura

Severidad típica:

Preventive