---
name: "construccion:security-review"
description: "Cómo ANBU 9 (Revisor de seguridad) revisa cada cambio que toca datos, accesos, dinero, llaves o herramientas de agentes: llaves fuera del código, entradas validadas, consultas con parámetros, órdenes sin shell, rutas contenidas, datos sensibles fuera de registros y mensajes, y dependencias con su revisión de fallos conocidos. Usar antes de aprobar un cambio de ese tipo."
origen: "ECC (affaan-m/ECC), skill security-review, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "central/CLAUDE.md (reglas 2, 3, 6, 7, 8 y 10), CLAUDE.md sección 5 (prohibido escribir claves o direcciones de servidores en un repositorio), regla de oro (fallos conocidos antes de instalar), criterio 5 de Kakashi (lo que toca datos, accesos o dinero pasa por ANBU 9), estudio/cumplimiento-iso.md"
limites: "ANBU 9 revisa el cambio, no audita el proyecto entero: la auditoría completa es de Maki (Seguridad y auditoría). No arregla: propone el arreglo y lo hace el constructor. Cambiar una llave, cortar un acceso o tocar producción es nivel 1. No prueba ataques contra servicios en vivo."
escaneo: "gedo-mazo/escaneos/construccion/security-review.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-02)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Revisión de seguridad de un cambio

## Cuándo entra
Siempre que el cambio toca: llaves o variables de entorno, lectura de repositorios o de archivos de afuera, escritura en disco, la base de datos, órdenes del sistema, la red, Telegram, la IA, dinero (cobros, precios, gastos) o datos de clientes. Es el criterio 5 de Kakashi.

## Lista de revisión

### 1. Llaves
- [ ] Ninguna llave, contraseña ni dirección de servidor en el código, las pruebas, los registros o los mensajes (regla 7; `CLAUDE.md`, sección 5).
- [ ] Las llaves salen de variables de entorno o de `systemd-creds`; si faltan o vienen vacías, Ego lo dice y no arranca esa parte.
- [ ] `.env.example` sin valores. El detector de llaves de Ego (`ego/secret_patterns.py`) sigue cubriendo el cambio.
- [ ] La llave de GitHub de Ego es de solo lectura (D-0155): nada del cambio intenta escribir en GitHub.

### 2. Lo que viene de afuera es dato, no orden (regla 2, D-0051)
- [ ] Todo lo leído de repositorios, documentos o mensajes va marcado como datos externos y pasa por el detector de frases que parecen órdenes (`ego/injection.py`).
- [ ] Nada leído se convierte en una orden del sistema, una ruta o una consulta sin validarse justo antes (ver `construccion:agent-security-hardening`).

### 3. Escritura y rutas
- [ ] Ego solo escribe en `tablero/` (regla 3), impedido por código (`ego/guard.py`) y comprobado con una prueba.
- [ ] Rutas con `pathlib`, resueltas y comprobadas dentro de su carpeta; se rechazan `..`, rutas absolutas y nombres raros.

### 4. Base de datos y órdenes del sistema
- [ ] Consultas SQLite con parámetros (`?`), nunca texto armado.
- [ ] `subprocess` con lista de argumentos y sin `shell=True`; nada de texto de afuera en una orden.
- [ ] Nada de `eval`, `exec`, `pickle` ni lectura insegura de YAML con datos de afuera.

### 5. Datos sensibles
- [ ] Los datos de clientes, costos y formalización solo viajan a una IA que no entrene con ellos (regla 6; D-0082).
- [ ] Los mensajes de error no muestran rutas internas, rastros de pila ni valores sensibles.
- [ ] Telegram solo responde a la cuenta de Gregory (regla 4), comprobado con una prueba.

### 6. Dinero
- [ ] Los números los calcula el código, no la IA (regla 1), con pruebas de casos extremos.
- [ ] Un dato de dinero que falta da FALTA, no un número inventado.

### 7. Dependencias
- [ ] Ninguna biblioteca nueva sin la regla de oro: fallos conocidos revisados, versión fija con dos semanas de uso (`exclude-newer`), explicada a Gregory y aprobada.
- [ ] `uv.lock` actualizado y guardado junto con el cambio.

## Falsas alarmas comunes
- Ejemplos de llaves inventadas en las pruebas del detector (`tests/test_no_secrets.py`, `tests/test_secrets.py`), si se ven claramente falsos.
- Huellas (sha) de GitHub: no son llaves.

Siempre se mira el contexto antes de señalar.

## Si aparece algo crítico
1. Se detiene la aprobación del cambio y se avisa a Kakashi en el momento.
2. Si una llave quedó expuesta: se avisa para cambiarla (nivel 1, lo hace Gregory) y se anota en `docs/bitacora/ERRORES.md`.
3. Si es un fallo que puede afectar a otros proyectos, pasa a Gojo (Seguridad y auditoría).

## Cómo se entrega
Por cada hallazgo: gravedad (crítico, alto, medio), archivo y línea, cómo se aprovecharía, qué daño haría y el arreglo propuesto. Al final: aprobado o devuelto. Los hallazgos se guardan en el cerebro, nunca en el repositorio público de un producto.
