# Estado Actual del Proyecto

## Descripción General

El proyecto se encuentra en la fase inicial de construcción de la arquitectura base.

Actualmente se han implementado los primeros componentes del sistema que permiten simular un entorno transaccional y comenzar a detectar incidentes.

---

## Componentes Implementados

### Simulator API

Se implementó una API utilizando FastAPI que simula métricas de un sistema de pagos.

Endpoints disponibles:

GET /metrics

Devuelve métricas simuladas como:

- transactions_per_second
- p50_latency_ms
- p95_latency_ms
- p99_latency_ms
- error_rate
- timeout_rate
- queue_depth
- retry_rate
- fraud_service_latency
- db_latency

---

### Simulación de Incidentes

El simulador permite activar incidentes manualmente mediante endpoints:

POST /simulate/retry-storm  
POST /simulate/fraud-down  
POST /simulate/db-latency  
POST /simulate/clear

Estos incidentes modifican el comportamiento de las métricas para simular fallas reales.

---

### Collector

Se implementó un servicio en Python que:

- consulta `/metrics` cada segundo
- mantiene una ventana de métricas en memoria
- ejecuta reglas básicas de detección
- imprime alertas en consola

---

### Rule Engine Inicial

Se implementaron reglas básicas para detectar:

- caída del servicio antifraude
- retry storm
- alta latencia de base de datos
- aumento de p99 latency

Estas reglas funcionan actualmente de forma determinística.

---

## Próximos Pasos

Las siguientes etapas del proyecto incluyen:

1. introducir un event bus
2. desacoplar generación de alertas
3. implementar Redis Streams
4. crear servicio de notificación
5. preparar arquitectura para integración futura con Kafka

---

## Estado del Desarrollo

Fase actual:

Arquitectura base funcional

Componentes activos:

- Simulator API
- Collector
- Rule Engine básico

Componentes pendientes:

- Event Bus
- Notifier
- Persistencia de eventos