# Revisión del paso 10 de la fase 2 de Ego (unir los cálculos)

Sesión 2026-12-18 13:58, rama `trabajo/2026-12-18-1358`. Pruebas de ANBU 4 primero (`e7c0cdb`: 54 en rojo, 899 en verde); código (`1094e6e`); ANBU 4 corrige un dato de prueba mal armado que devolvió el constructor (E-0039) y suma cinco pruebas (`812063b`): 959 pasan; ruff, formato y mypy limpios; cobertura 98 % (módulos de cálculo al 100 %, `github.py` 95 %).

## Primera ronda de revisiones (sobre `812063b`)
Criterio de corte: solo un alto o crítico abre vuelta.

### ANBU 5 · APROBADO con avisos
1. M1, medio, `ego/calc.py:73`: `brain_branch` vale `"main"` por omisión, pero `__main__.py:139` sincroniza el cerebro desde la rama que diga `brain_branch()` (puede ser `trabajo/…`); en el paso 11, sin ese dato, el plan saldría de una rama y los cambios, pruebas y `last_change` de `main`, mezclados sin aviso. Arreglo: obligatorio, sin valor por omisión; prueba con el cerebro en `trabajo/…` que compruebe que los pedidos van a esa rama.
2. M2, medio, `ego/calc.py:136`: `except GitHubError` atrapa también `GitHubBlocked` y lo deja como «no se pudo pedir a GitHub la fecha…», contra la regla de `_latest_run` (`projects.py:199-201`). Arreglo: tratar `GitHubBlocked` aparte.
3. B1, bajo, `ego/goals.py:240-246`: la puntuación se borra sin dejar espacio: «Acme S. A.» da `acme s a` y «Acme S.A.» `acme sa` (dos clientes); igual «Coca-Cola» y «Coca Cola». La regla no lo dice.
4. B2, bajo, `ego/projects.py:166-195`: a su juicio una llave rechazada ya frena antes (`__main__.py:139-144`); a mitad solo puede agotarse el límite. El `except GitHubBlocked: raise` de `_latest_run` no frena la lectura porque el `except GitHubError` de fuera lo atrapa: ajustar el comentario de la línea 197.
5. B3, bajo, `ego/calc.py:103-119`: «un proyecto roto no detiene a los demás» está probado solo para fallos de GitHub; los lectores de fechas atrapan `ValueError`, no ve caso hoy. Propone no poner un `except Exception` general (sería tragarse errores) y anotarlo como decisión consciente.
- Fuera del cambio: `status_file.py:304` copia la fecha del cobro tal cual (solo cifras y guiones, por su forma; ANBU 9 ya lo vio sin riesgo en la tercera ronda).

### ANBU 9 · APROBADO
1. Medio, `ego/projects.py:175` (y lo mismo de antes en `:135`): `read_brain_status` atrapa la llave rechazada y el límite agotado y los deja como nota; el cerebro sale amarillo «sin dato» y ese amarillo queda guardado; la lectura sigue pidiendo con la llave bloqueada. Arreglo: dejar pasar `GitHubBlocked` antes de atrapar el resto; prueba: llave rechazada al leer el cerebro detiene la lectura y no guarda ningún semáforo.
2. Bajo, `ego/calc.py:118` y `ego/metrics.py:60`: las notas mezclan frases fijas con texto copiado (tarea con fecha rara, línea de espera), igual el nombre de la fase y lo que se espera del cliente; la marca `copied` se pierde al volverse nota. **Condición para aprobar el paso 11:** todo lo leído de los proyectos va a la IA siempre dentro del bloque de datos externos (regla 2 de `central/CLAUDE.md`), con una prueba de una orden escondida en un PLAN.md.
3. Bajo, `tests/test_calc.py:436-439`: la prueba excluye todas las tablas que empiezan por `search_index`; excluir solo `documents` y los nombres exactos de las tablas internas de la búsqueda.
4. Bajo, `ego/github.py:233` (de antes): el error «el archivo «{path}» … no es texto en UTF-8» repite la ruta; cambiarlo por un mensaje fijo como `INVALID_PATH`.
- Sin gravedad: una letra parecida de otro alfabeto (la «а» cirílica) haría contar dos veces a un cliente; solo Gregory escribe en `clientes/README.md`.

### Segundo revisor (Sonnet, sin ver las otras) · DEVUELTO
1. **Alto**, `ego/projects.py:175` (`read_brain_status`) y `ego/calc.py:136` (`_plan_changed_at`): `except GitHubError` atrapa `GitHubBlocked` (hereda de `GitHubError`, `github.py:345`); llave vencida o límite agotado a mitad pasa como nota y el ciclo guarda semáforos como si fuera un fallo normal. Rompe la regla «a blocked key is never hidden» que `_latest_run` y `_read_one` cumplen. Arreglo: `except GitHubBlocked: raise` antes de `except GitHubError` en los dos sitios; dos pruebas (401 y límite agotado: cerebro y `last_change`).
2. Medio, `ego/goals.py:231` (`_client_key`): «Juan-Pérez» y «Juan Pérez», «Acme,SA» y «Acme SA», «Acme S.A.» y «Acme S. A.» cuentan como dos clientes (meta cumplida de más). Arreglo: comparar sin ningún espacio.
3. Bajo: un enlace de referencia `[Acme][1]` da «acme1» y una imagen `![logo](a.png) Acme` da «logo acme».
4. Bajo: `compute_all` no aísla cada proyecto ante errores que no son de GitHub; 3000 combinaciones raras no rompieron nada; propone un `try/except Exception` por proyecto.

## Vuelta corta (lo que se arregla ahora; pruebas de ANBU 4 primero)
Elecciones de la IA (provisionales, D-0157), anotadas en D-0195:
1. Llave rechazada o límite agotado en `read_brain_status` y `_plan_changed_at`: se deja pasar (`GitHubBlocked` se relanza): la lectura se detiene con su aviso y no se guarda ningún semáforo de esa lectura. Dos de tres revisores lo pidieron así y es la regla escrita de Ego. `_read_one` (fase 1, ya aprobada con su prueba) no cambia en esta vuelta. Se ajusta el comentario de `_latest_run` (ANBU 5, B2).
2. `brain_branch` obligatorio, sin valor por omisión, con su prueba en una rama `trabajo/…` (ANBU 5, M1).
3. Nombres de clientes: además de D-0194, se ignoran también los espacios («Juan-Pérez» = «Juan Pérez», «Acme S. A.» = «Acme S.A.», «Coca-Cola» = «Coca Cola»); «Peña» y «Pena» siguen siendo dos. Un enlace de referencia `[Acme][1]` vale su texto y una imagen `![…](…)` no cuenta como parte del nombre.
4. ANBU 9 bajos 3 y 4: exclusión exacta de tablas en la prueba; mensaje fijo en el error de UTF-8.
5. No se agrega un `except Exception` general por proyecto (ANBU 5, B3, y Sonnet, bajo 4): sería tragarse errores; decisión consciente, anotada.
6. Para el paso 11 (no ahora): ANBU 9 bajo 2 (todo lo leído de los proyectos va a la IA como dato externo) es condición para aprobarlo.

## Segunda ronda (vuelta corta, sobre `d2766fa`)
- Pruebas de ANBU 4 primero (`7e330af`: 17 en rojo, 962 en verde); arreglo (`d2766fa`, solo `central/ego/`): 979 pasan; ruff, formato y mypy limpios; cobertura 98 % (módulos de cálculo al 100 %, `github.py` 96 %).
- **Segundo revisor (Sonnet): APROBADO.** Sus cuatro hallazgos resueltos o aceptados; sin hallazgos nuevos. Efecto a saber: al quitar los espacios, «Ana María» y «Anamaría» cuentan como el mismo cliente (aceptable).
- **ANBU 9: APROBADO.** Medio 1, bajos 3 y 4 cerrados; bajo 2 queda como condición del paso 11 (D-0195 punto 5). Nuevos:
  - Bajo: `_read_one` (`projects.py:135`, fase 1) sigue convirtiendo la llave rechazada o el límite agotado en nota de proyecto no leído. Hoy queda cubierto (la copia del cerebro falla antes, o `compute_all` choca con el mismo límite al leer el cerebro y no guarda nada); el hueco es un límite corto que se libera entre la lectura del proyecto y la del cerebro: se guardaría un amarillo falso de ese proyecto. Recomendación: que en el paso 11 `_read_one` también lo deje pasar; se decide al conectar `compute_all`.
  - Sin gravedad de seguridad: `_client_key` sin espacios junta «Mar Azul» y «Mara Zul»; cuenta de menos, nunca de más; ningún nombre sale en notas ni en la base. Es lo decidido en D-0195 punto 3.
