# Principios del Sistema

Estos principios definen reglas de arquitectura que no deben violarse.

---

# Arquitectura Orientada a Eventos

Los componentes deben comunicarse mediante eventos siempre que sea posible.

Esto permite escalabilidad y desacoplamiento.

---

# Separación de Responsabilidades

Cada servicio debe tener una única responsabilidad clara.

Ejemplo:

Collector → recolectar métricas  
Rule Engine → detectar incidentes  
Notifier → enviar alertas

---

# Ruta Caliente de Baja Latencia

Las alertas críticas deben generarse lo más rápido posible.

Por esta razón se utiliza Redis Streams para la ruta caliente.

---

# Historial de Eventos

Kafka será utilizado como backbone histórico para permitir replay y análisis avanzado.

---

# Determinismo en Alertas

Las alertas críticas deben ser generadas mediante reglas determinísticas.

Esto garantiza comportamiento predecible.

---

# IA como Enriquecimiento

La IA puede:

- resumir incidentes
- sugerir causas
- recomendar acciones

La IA nunca debe disparar alertas críticas directamente.

---

# Evolución Progresiva

El sistema debe evolucionar por fases.

No se deben introducir tecnologías complejas antes de validar la arquitectura base.