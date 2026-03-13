# Plantilla de Continuidad entre Chats

Este documento se utiliza cuando se inicia un nuevo chat para continuar el proyecto.

Debe incluir un resumen del estado actual y el siguiente paso.

---

# Estado Actual

Componentes implementados:

- Simulator API
- Incident simulation endpoints
- Collector
- Rule engine básico

Arquitectura actual:

Simulator API  
↓  
Collector  
↓  
Rule Engine  
↓  
Console Alert

---

# Próximo Paso

Implementar Event Bus usando Redis Streams.

Objetivo:

Desacoplar generación de alertas del sistema de notificación.

Nueva arquitectura esperada:

Simulator API  
↓  
Collector  
↓  
Rule Engine  
↓  
Redis Streams  
↓  
Notifier

---

# Recordatorios Arquitectónicos

- Redis es la ruta caliente de alertas.
- Kafka será integrado en fases posteriores.
- Las alertas críticas deben ser determinísticas.
- La IA no participa en el camino crítico de alertas.

---

# Solicitud al GPT

Antes de continuar el proyecto:

1. Lee el estado actual.
2. Resume el estado del sistema.
3. Confirma el siguiente paso.
4. Continúa el desarrollo desde ese punto.