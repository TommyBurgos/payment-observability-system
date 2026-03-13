# Plan de Construcción

Este documento define el orden en que se construirá el sistema.

El objetivo es evitar introducir complejidad antes de validar cada componente.

---

# Fase 1 — Arquitectura Base

Objetivo:

Construir un pipeline funcional de monitoreo.

Componentes:

Simulator API  
Collector  
Rule Engine básico

Estado:

Completado

---

# Fase 2 — Arquitectura Event Driven

Objetivo:

Desacoplar generación de alertas del motor de detección.

Componentes:

Redis Streams  
Alert Event Publisher  
Notifier Service

Resultado esperado:

El collector ya no imprime alertas directamente.

Las alertas se publican como eventos.

---

# Fase 3 — Notificación Multicanal

Objetivo:

Enviar alertas a operadores.

Canales posibles:

Email  
WhatsApp  
Slack  
PagerDuty

---

# Fase 4 — Persistencia de Eventos

Objetivo:

Mantener historial de incidentes.

Opciones:

Kafka  
Event Store  
Database

---

# Fase 5 — Backbone Kafka

Objetivo:

Introducir Kafka como backbone histórico.

Beneficios:

- replay de eventos
- análisis histórico
- mayor resiliencia

---

# Fase 6 — Procesamiento Stateful

Objetivo:

Detectar patrones complejos y correlación entre eventos.

Componentes:

Stateful Stream Processor  
Correlation Engine

---

# Fase 7 — Inteligencia Operacional

Objetivo:

Enriquecer alertas con análisis contextual.

Uso de IA:

- resumen de incidentes
- causa probable
- acciones recomendadas

La IA nunca debe disparar alertas críticas por sí sola.