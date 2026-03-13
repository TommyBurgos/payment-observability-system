# Estándares de Código

Este documento define las convenciones de desarrollo del proyecto.

---

# Lenguaje Principal

Python

Versión mínima recomendada:

Python 3.11+

---

# Estilo de Código

Se utilizará el estándar:

PEP8

Herramientas recomendadas:

black  
ruff  
isort

---

# Nombres de Archivos

snake_case

Ejemplo:

collector_service.py

---

# Nombres de Variables

snake_case

Ejemplo:

retry_rate  
queue_depth

---

# Nombres de Clases

PascalCase

Ejemplo:

RuleEngine  
MetricsCollector

---

# Logging

Todos los servicios deben utilizar logging estructurado.

Evitar prints en producción.

---

# Manejo de Errores

Todo servicio debe manejar excepciones de red, timeout y parsing.

Nunca permitir que una excepción detenga el proceso principal.

---

# Tests

Cada componente crítico debe incluir pruebas unitarias.

Herramienta recomendada:

pytest