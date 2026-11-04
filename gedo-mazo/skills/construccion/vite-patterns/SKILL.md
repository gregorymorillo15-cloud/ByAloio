---
name: "construccion:vite-patterns"
description: "Cómo ANBU 7 (Revisor web) revisa la configuración de Vite (y de electron-vite): variables de entorno sin secretos en la pantalla, mapas de código apagados al publicar, comprobación de tipos aparte porque Vite no la hace, caché vieja y lo que cambia entre desarrollo y la versión armada. Usar al tocar vite.config.ts, electron.vite.config.ts o las variables de entorno."
origen: "ECC (affaan-m/ECC), skill vite-patterns, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Documentación oficial de Vite (vite.dev: variables de entorno, opciones de compilación) y de electron-vite; CLAUDE.md sección 5 (prohibido escribir claves en un repositorio)"
limites: "ANBU 7 revisa y propone; no cambia la configuración por su cuenta. Cambiar la versión de Vite, Electron o un complemento es instalar (nivel 1, regla de oro). Publicar o desplegar es nivel 1."
escaneo: "gedo-mazo/escaneos/construccion/vite-patterns.md (primer escaneo del 2026-11-03, original revisado al 0 % por su encabezado; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Vite en ALOIO

Vite arma las pantallas de Reels Studio (con electron-vite), J-ROD y Pixel Fund. Primero se mira la versión en `package.json`: las opciones cambian entre versiones (Reels Studio usa Vite 5).

## Secretos (lo más importante)
- **Una variable `VITE_` no es secreta.** Se copia dentro del código que llega a la pantalla al armar; se puede leer aunque se comprima. Solo van ahí valores públicos (una dirección pública, un interruptor).
- Las claves (de la IA, de una base de datos) viven en el proceso principal de Electron o en un servidor, leídas de un archivo fuera del repositorio (por ejemplo `~/.aloio/…`), nunca en la pantalla.
- `loadEnv(modo, raíz, '')` carga **todas** las variables, también las secretas: se pide la lista de prefijos (`['VITE_']`).
- `envPrefix: ''` expone todo: hallazgo crítico.
- `.env.local`, `.env.*.local`, `dist/`, `out/` y `node_modules/.vite` van en `.gitignore`.

## Al armar
- `build.sourcemap` apagado en lo que se entrega: los mapas dejan leer el código original.
- **Vite no comprueba tipos**, solo traduce. El proyecto necesita su `typecheck` (`tsc --noEmit`) aparte, y debe correr en sus pruebas.
- Lo que funciona en desarrollo puede fallar armado: se prueba con la versión armada (`build` y `preview`) antes de dar algo por terminado. `preview` no es un servidor para producción.
- No partir cada biblioteca en su propio trozo: salen cientos de archivos.

## Errores comunes
- Caché vieja en `node_modules/.vite` después de cambiar dependencias o de rama: errores fantasma; se borra esa carpeta.
- `require()` en código de pantalla: Vite trabaja con `import`.
- En un monorepo, Vite no sirve archivos fuera de su raíz; se permite la carpeta padre con `server.fs.allow`, solo la necesaria.
- En Electron, la variable de entorno `ELECTRON_RUN_AS_NODE` hace que Electron arranque como Node; Reels Studio la vacía en sus órdenes con `cross-env`.

## Lo que se señala

| Gravedad | Qué |
|---|---|
| Crítico | Clave en una variable `VITE_`, `envPrefix: ''` o `loadEnv` sin prefijos |
| Alto | Mapas de código encendidos en lo que se entrega; proyecto sin comprobación de tipos |
| Medio | Alias de rutas repetidos a mano; caché vieja como causa de un error |

## Lo que se cambió del original y por qué
- Se quitaron la configuración de servidor de Node (SSR), el modo librería y los contenedores: ningún proyecto de ALOIO los usa hoy con Vite.
- Se quitaron recomendaciones de complementos (`vite-plugin-checker`, `vite-tsconfig-paths`): instalar es nivel 1; basta con `tsc --noEmit`.
- Se agregó lo propio de Electron y de dónde salen las claves en ALOIO.
