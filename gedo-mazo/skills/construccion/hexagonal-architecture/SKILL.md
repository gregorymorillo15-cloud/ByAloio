---
name: "construccion:hexagonal-architecture"
description: "Cómo ANBU 2 (Arquitecto) separa la lógica del negocio de lo de afuera (IA, disco, GitHub, base de datos, pantalla) con puertos y adaptadores: el caso de uso pide lo que necesita por un puerto, cada servicio externo es un adaptador cambiable y todo se conecta en un solo lugar. Usar al diseñar una pieza que habla con servicios que pueden cambiar, como el motor de IA de Reels Studio."
origen: "ECC (affaan-m/ECC), skill hexagonal-architecture, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Ficha de ANBU 2; Alistair Cockburn, «Hexagonal architecture» (patrón de puertos y adaptadores); construccion:python-patterns (Protocol para dobles en las pruebas); central/CLAUDE.md (Ego con transporte inyectado)"
limites: "ANBU 2 propone; no reorganiza un proyecto con arquitectura aprobada sin pasar por Kakashi. No se aplica a un programa pequeño donde agrega más capas que valor: se dice cuándo no conviene."
escaneo: "gedo-mazo/escaneos/construccion/hexagonal-architecture.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash, Write"
---

# Puertos y adaptadores

Ejemplo real: Reels Studio necesita que la IA clasifique tomas y escriba guiones. Hoy prueba con NVIDIA (D-0027 del proyecto) y al final usará Claude. Si el código de la clasificación llama directo a NVIDIA, cambiar de proveedor obliga a tocar la lógica. Con un puerto `ModeloDeVision` y dos adaptadores (`AdaptadorNvidia`, `AdaptadorClaude`), se cambia uno por otro sin tocar la clasificación.

## Las piezas
- **Caso de uso:** la tarea del negocio («clasificar las tomas de un tour»). Solo ordena pasos; no sabe de HTTP, de archivos ni de proveedores.
- **Puerto de salida:** lo que el caso de uso necesita de afuera, dicho como una interfaz (`Protocol` en Python, `interface` en TypeScript): «dame la descripción de esta imagen».
- **Adaptador:** la implementación concreta del puerto (NVIDIA, Claude, un doble para pruebas). Aquí viven la llave, los reintentos y el formato del proveedor.
- **Puerto de entrada:** cómo se le pide el trabajo al caso de uso (la pantalla, una orden, un mensaje del motor).
- **Raíz de composición:** un solo lugar donde se elige qué adaptador va en cada puerto, según la configuración.

## Cómo se hace
1. Escribir el caso de uso como una función o clase con lo que recibe y lo que entrega.
2. Definir primero los puertos de salida que necesita.
3. Escribir el caso de uso usando solo esos puertos.
4. Escribir los adaptadores en el borde.
5. Conectar todo en la raíz de composición.
6. Probar por partes: el caso de uso con dobles de los puertos; cada adaptador contra su servicio (o su respuesta grabada).

## Orden de carpetas sugerido
```
dominio/      tipos y reglas del negocio
casos/        casos de uso
puertos/      interfaces
adaptadores/  nvidia/, claude/, disco/, …
arranque      raíz de composición
```

## Lo que se señala
- El caso de uso importa un SDK de un proveedor o lee una variable de entorno.
- Un puerto con la forma del proveedor («respuesta de NVIDIA») en lugar de la forma que necesita el negocio.
- Adaptadores elegidos con `if` regados por el código en lugar de en un solo lugar.
- Capas de más en un programa de pocas funciones, donde basta con una función con su transporte inyectado (así está hecho Ego).

## Pasar un sistema que ya existe
1. Elegir un caso de uso con dolor real (por ejemplo, el que tiene a Japón escrito dentro, en Reels Studio).
2. Sacar su dependencia externa a un puerto.
3. Mover el código del proveedor a un adaptador.
4. Probar con un doble.
5. Repetir con el siguiente; nada de reescribir todo de una vez.

## Lo que se cambió del original y por qué
- Se cambió el ejemplo de TypeScript genérico por el caso de la IA de Reels Studio y se agregó cuándo no conviene.
- Se quitó la tabla de equivalencias de varios lenguajes: en ALOIO se usan Python y TypeScript.
