# Registro de Decisiones Arquitectónicas

Este documento registra decisiones técnicas importantes tomadas durante el desarrollo del sistema.

Cada decisión debe incluir contexto y justificación.

---

## D-001

Uso de FastAPI para el Simulator API.

Motivo:

FastAPI permite crear APIs rápidas con muy poca configuración y facilita pruebas durante el desarrollo inicial del sistema.

---

## D-002

Uso de Python para el Collector inicial.

Motivo:

Python permite desarrollar rápidamente la lógica de recolección y detección mientras se valida el diseño del sistema.

---

## D-003

Separación entre detección y notificación.

Motivo:

El Collector no debe enviar alertas directamente.

Las alertas deben publicarse como eventos para permitir múltiples consumidores.

---

## D-004

Introducción de Redis Streams como Event Bus inicial.

Motivo:

Redis Streams ofrece baja latencia y facilidad de implementación para la primera versión del sistema.

---

## D-005

Integración futura de Kafka como backbone histórico.

Motivo:

Kafka permite retención de eventos, replay y procesamiento avanzado de streams.

---

## D-006

La IA no será utilizada para disparar alertas críticas.

Motivo:

Las alertas críticas deben ser determinísticas y de baja latencia.

La IA se utilizará únicamente para análisis y enriquecimiento de alertas.