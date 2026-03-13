# Arquitectura Objetivo

El sistema será construido en múltiples fases para permitir evolución controlada de la arquitectura.

---

# Fase v1

Arquitectura inicial enfocada en detección rápida de incidentes.

Componentes:

Simulator API  
Collector  
Rule Engine  
Redis Streams  
Notifier

Flujo:

Simulator API  
↓  
Collector  
↓  
Rule Engine  
↓  
Redis Streams  
↓  
Notifier

Objetivo:

- detección determinística de incidentes
- alertas rápidas
- arquitectura desacoplada
- separación entre detección y notificación

---

# Fase v2

Integración de Kafka como backbone histórico de eventos.

Flujo:

Simulator API  
↓  
Collector  
↓  
Kafka Event Log  
↓  
Stream Processor  
↓  
Redis Streams  
↓  
Notifier

Objetivo:

- retención histórica de eventos
- replay de incidentes
- análisis de patrones
- mayor capacidad de correlación

---

# Fase v3

Procesamiento stateful avanzado sobre Kafka.

Flujo:

Kafka Event Log  
↓  
Stateful Stream Processor  
↓  
Correlation Engine  
↓  
Alert Engine  
↓  
Notifier

Objetivo:

- detección avanzada de incidentes
- reducción de falsos positivos
- correlación multi-evento
- análisis de tendencias

---

# Componentes Principales

## Simulator API

Simula métricas de sistemas de pagos.

## Collector

Recolecta métricas periódicamente.

## Rule Engine

Evalúa reglas determinísticas de alerta.

## Redis Streams

Ruta caliente para propagación rápida de eventos.

## Kafka

Backbone histórico para eventos del sistema.

## Stream Processor

Procesa eventos en tiempo real y aplica lógica stateful.

## Notifier

Envía alertas a operadores mediante múltiples canales.