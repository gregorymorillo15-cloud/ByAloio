# Estado en vivo de los proyectos de ALOIO

Esta rama del cerebro la escriben solos los proyectos (método ALOIO, D-0079). No se edita a mano.

- Cada vez que un proyecto sube algo a GitHub desde la PC de Gregory, su `scripts/cerebro.sh avisar` copia aquí, en `proyectos/<proyecto>/`, su `ESTADO.md`, `PLAN.md`, decisiones, errores, historia, la última sesión y un `vivo.md` (rama, último cambio, ramas sin unir). También rehace el índice `proyectos/README.md`.
- Antes de subir, se revisa que nada parezca una clave o una dirección de servidor; si algo lo parece, ese archivo no se copia y `vivo.md` lo avisa.
- `RAMA-DEL-CEREBRO` dice en qué rama vive hoy el cerebro. Los proyectos leen el cerebro de esa rama al iniciar cada sesión. Cuando la rama `personajes-oficina` se una a `main`, se cambia aquí a `main` (una sola línea).
