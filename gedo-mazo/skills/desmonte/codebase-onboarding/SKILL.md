---
name: "desmonte:codebase-onboarding"
description: "Cómo Dwun (Desmontador) arma el mapa de un código que no conoce sin leerlo entero: reconocimiento de paquetes, tecnología y puntos de entrada; mapa de carpetas y del camino de un dato; costumbres del código; y una guía corta con dónde mirar cada cosa. Usar al empezar a estudiar una herramienta o un repositorio ajeno."
origen: "ECC (affaan-m/ECC), skill codebase-onboarding, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Ficha de Dwun (gedo-mazo/agentes/empresa/aprobado-2026-10-30/fichas-construccion-seguridad-desmonte.md), desmonte:desmonte-en-limpio, D-0092"
limites: "Solo lee. No ejecuta el código estudiado fuera de una caja aislada, no lo instala ni corre sus órdenes de instalación. En una reconstrucción en limpio, la guía no lleva código del original. No escribe un CLAUDE.md en un repositorio ajeno."
escaneo: "gedo-mazo/escaneos/construccion/codebase-onboarding.md (primer escaneo del 2026-10-30); segundo escaneo de esta versión en gedo-mazo/escaneos/desmonte/codebase-onboarding.md (2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Mapa de un código ajeno

## Fase 1 · Reconocimiento (sin leer todo)
1. Archivos de paquetes: `package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, `pom.xml` y parecidos. Dicen el lenguaje, las bibliotecas y las órdenes.
2. Tecnología: qué marco usa (React, Electron, Qt, FastAPI…), por sus archivos de configuración.
3. Puntos de entrada: el `main`, el proceso principal, la primera pantalla.
4. Carpetas de arriba, sin entrar en las generadas (`node_modules`, `dist`, `build`, `.git`).
5. Configuración y herramientas: integración continua, contenedores, `.env.example`.
6. Pruebas: dónde están y con qué se corren.
7. **Licencia** (para `desmonte:desmonte-en-limpio`).

## Fase 2 · Mapa
- Tecnología con versiones.
- Forma: monolito, monorepo, app de escritorio con pantalla y proceso principal, servicio.
- Qué hace cada carpeta importante, en una línea.
- **Camino de un dato:** una acción de la persona (por ejemplo, «cortar un clip en la línea de tiempo»), desde el clic hasta el resultado guardado, con los archivos por donde pasa.

## Fase 3 · Costumbres
Cómo nombra los archivos, cómo maneja errores, cómo guarda el estado, cómo hace lo asíncrono. Si hay historial, cómo escribe sus guardados.

## Fase 4 · Guía
Un archivo corto (en la especificación del desmonte, no en el repositorio ajeno):
- Qué es y para quién, en 2 o 3 frases.
- Tabla de tecnología.
- Mapa de carpetas.
- Camino de un dato.
- «Para hacer X, mira Y».
- Lo que no se pudo entender: **SIN CONFIRMAR**.

## Lo que se cambió del original y por qué
- Se quitó la segunda salida (escribir un `CLAUDE.md` para el repositorio): Dwun estudia código ajeno, no lo prepara para trabajar en él.
- Se quitaron las órdenes de instalar y arrancar el proyecto: ejecutar lo estudiado solo va en una caja aislada (D-0117 (WEB)).
- Se agregó la licencia al reconocimiento y la regla de no copiar código en una reconstrucción en limpio.
