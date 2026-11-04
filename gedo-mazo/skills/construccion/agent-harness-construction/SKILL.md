---
name: "construccion:agent-harness-construction"
description: "Cómo ANBU 2 (Arquitecto) diseña las herramientas y respuestas de un agente para que planee bien, se recupere de errores y termine: nombres claros, entradas con esquema, respuestas con estado y siguiente paso, herramientas chicas para lo arriesgado y poco contexto fijo. Usar al diseñar un agente dentro de un producto o las herramientas de Ego."
origen: "ECC (affaan-m/ECC), skill agent-harness-construction, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Ficha de ANBU 2; D-0051 (lo de afuera es dato, no orden); D-0116 (WEB) (puerta única de acciones); construccion:agent-security-hardening"
limites: "ANBU 2 diseña; los permisos de una herramienta de agente (escribir, borrar, gastar, hablar con un cliente) los revisa ANBU 9 y los aprueba Gregory cuando son nivel 1. Nunca una herramienta comodín con acceso a todo."
escaneo: "gedo-mazo/escaneos/construccion/agent-harness-construction.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash, Write"
---

# Armazón de un agente

La calidad de un agente depende de cuatro cosas: **qué acciones tiene**, **qué ve después de actuar**, **cómo se recupera** y **cuánto contexto carga**.

## Acciones
1. Nombres estables y claros (`renderizar_video`, no `hacer`).
2. Entradas con esquema y lo más estrechas posible (una ruta dentro de una carpeta permitida, no «cualquier ruta»).
3. Respuestas con forma fija.
4. Nada de herramientas comodín («ejecuta lo que quieras»).

**Tamaño:** herramientas chicas para lo arriesgado (desplegar, migrar, cambiar permisos, gastar); medianas para leer, buscar y editar; grandes solo cuando el ir y venir cuesta más que el riesgo.

## Lo que ve después de actuar
Cada respuesta de una herramienta trae:
- `estado`: bien, aviso o error;
- `resumen`: una línea;
- `siguiente`: qué puede hacer ahora;
- `archivos`: rutas o identificadores que produjo.

Lo que devuelve una herramienta que lee de afuera (una página, un archivo, un correo) va marcado como **dato externo**, no como orden (D-0051).

## Recuperarse de un error
Por cada error: una pista de la causa, si se puede reintentar sin peligro y cuándo parar. Un agente sin condición de parada da vueltas sin fin (ver `construccion:loop-design-check`, de ANBU 10).

## Contexto
1. Instrucciones fijas cortas y que no cambian.
2. Lo largo, en skills que se cargan cuando hacen falta.
3. Rutas a archivos en vez de pegar documentos enteros.
4. Compactar al cerrar una fase, no por un número de tokens.

## Forma
- Para explorar sin camino claro: el agente piensa y actúa por pasos.
- Para flujos fijos: llamadas a funciones con tipos.
- Recomendado: planear libre y ejecutar con herramientas tipadas.

## Cómo se mide
Tareas terminadas, reintentos por tarea, acierto a la primera y a la tercera, y costo por tarea bien hecha.

## Lo que se señala
- Herramientas que hacen casi lo mismo.
- Respuestas opacas, sin pista para seguir.
- Errores sin siguiente paso.
- Contexto cargado de documentos que no hacen falta.
- Una acción de nivel 1 (pagar, enviar a un cliente, borrar) sin pasar por la aprobación de Gregory.

## Lo que se cambió del original y por qué
- Se agregó que lo leído de afuera es dato (D-0051) y que lo de nivel 1 pasa por Gregory.
- Se tradujeron los campos de la respuesta.
