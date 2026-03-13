# Reglas de Alertas

Este documento define las reglas iniciales de detección de incidentes.

Las reglas deben ser determinísticas, rápidas de evaluar y diseñadas para minimizar falsos positivos.

Las alertas se clasifican en cuatro niveles de severidad.

---

# Niveles de Severidad

## Preventive

Indica un posible problema emergente que podría escalar si no se monitorea.

No requiere intervención inmediata.

Ejemplos:

- p99_latency_ms elevado
- aumento sostenido de traffic
- aumento gradual de retry_rate

---

## Medium

Indica degradación moderada del sistema.

Debe ser revisado por operadores.

Ejemplos:

- timeout_rate elevado
- error_rate creciente
- queue_depth aumentando rápidamente

---

## Immediate

Indica incidente activo que requiere intervención operativa.

Ejemplos:

- retry storm
- latencia crítica en base de datos
- crecimiento acelerado de cola

---

## Critical

Indica incidente grave que puede generar pérdidas financieras o interrupción del servicio.

Ejemplos:

- caída de servicio antifraude
- pérdida de confirmación de transacciones
- inconsistencias en procesamiento de pagos

---

# Reglas Iniciales

## Fraud Service Down

Condición:

fraud_service_latency == null

Severidad:

Critical

---

## Retry Storm

Condición:

retry_rate > 0.15 AND queue_depth > 50

Severidad:

Immediate

---

## Database Latency

Condición:

db_latency > 200

Severidad:

Immediate

---

## High p99 Latency

Condición:

p99_latency_ms > 200

Severidad:

Preventive

---

# Estrategias para Reducir Falsos Positivos

Las alertas deben considerar:

- ventanas de tiempo
- tendencias
- cooldown
- deduplicación

Ejemplo:

Una alerta de p99 latency no debe generarse por un único evento aislado.

Debe mantenerse por varias observaciones consecutivas.

---

# Cooldown

Después de emitir una alerta, el sistema debe evitar repetirla inmediatamente.

Esto previene saturación de alertas.

Cooldown sugerido:

Preventive: 2 minutos  
Medium: 1 minuto  
Immediate: 30 segundos  
Critical: sin cooldown