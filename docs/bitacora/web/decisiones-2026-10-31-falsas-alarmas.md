# Decisiones de ALOIO del 31 de octubre de 2026: falsas alarmas de SkillSpector (D-0123 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0122 (WEB), a las 09:53 del 2026-10-31). Rama `ampliar-agentes`.

## D-0123 (WEB) · 2026-10-31 · Cómo se manejan las falsas alarmas de SkillSpector
Gregory: «apruebo». Amplía D-0094, D-0109 y D-0110 sin bajar la guardia: más rápido con lo inofensivo, igual de estricto con lo que podría sacar datos.

**Punto de partida (revisión de los 104 informes de `gedo-mazo/escaneos/`, 2026-10-31):** no se detectó nada malicioso. Siete skills tuvieron avisos altos, tres con «no instalar» (`git-workflow` 63, `safety-guard` 54, `agent-evaluator` 54); todos falsas alarmas, aprobadas en D-0110. Un solo aviso real menor (versión sin fijar en `git-workflow`). Las nueve versiones adaptadas de Ego salieron con riesgo 0.

1. **Lista de falsas alarmas conocidas** en `gedo-mazo/falsas-alarmas.md`, que cuida Netero: cada tipo de aviso que se repite, con un ejemplo y el porqué. Primeras entradas, tomadas de los informes:
   - **TM1:** comandos delicados mostrados como ejemplo o como lo que no se hace.
   - **PE3:** menciones a archivos de claves (`.env`) para enseñar a protegerlos.
   - **AE1:** enlaces a otros archivos de la misma skill.
   - **P2:** comentarios para quien edita un archivo.
   - **LP3:** la skill no declara permisos.
   - **SC2, TR2, PE2:** listas de comandos permitidos o prohibidos que la skill usa para frenarlos.
   - **RA2:** guardar un plan, una nota o una copia que el usuario pide.
   - **EA2:** pasos o tablas de revisión.

   Cada aviso nuevo se compara contra la lista. Si encaja, se explica con su entrada; si no, se lee como nuevo.
2. **Línea roja que la lista nunca toca:** todo aviso que hable de **buscar o leer claves, enviar datos afuera, conectarse a un servidor, ejecutar algo descargado o dejar algo corriendo a escondidas** va siempre a Gojo, aunque se parezca a una entrada de la lista. Es lo que hacía la skill trampa de NVIDIA (riesgo 100, D-0109).
3. **Nuestras skills no disparan alarmas:** al adaptar o escribir una skill, (a) se declaran sus permisos en el encabezado (`allowed-tools`), lo que resuelve LP3, y (b) se reescriben los ejemplos que confunden al detector sin perder lo que enseñan. Se aplica a las adaptaciones pendientes y a los 12 borradores de D-0122 (WEB). El segundo escaneo al 100 % sigue igual (E-0011).
4. **Revisión con IA solo donde hace falta:** la etapa con IA de SkillSpector se usa solo en skills con avisos altos, con su llave aparte y su tope, midiendo su costo como la de Maki (D-0091). Activarla es nivel 1. Llave y tope: FALTA.
5. **Aprobación por lote:** a Gregory le llega un paquete con dos partes: las skills con solo falsas alarmas de la lista, cada una explicada, y las que tienen algo real o dudoso, ya revisadas por Gojo. Así se aprobó en D-0110; ahora es la forma fija.
6. **Medición:** Tengen repite el escaneo cada mes y anota cuántas falsas alarmas da cada tipo de aviso. Si un tipo resulta siempre falso, se documenta mejor; si alguna vez resulta real, sale de la lista. Cambiar la lista es nivel 1.

**Para aplicar en VS Code:**
- Crear `gedo-mazo/falsas-alarmas.md` con las entradas del punto 1, cada una con un informe de `escaneos/` como ejemplo.
- Agregar al paso 2 de la aduana de `CATALOGO.md`: «comparar contra `falsas-alarmas.md`; la línea roja va siempre a Gojo».
- Fichas: Netero (cuida la lista y arma el lote), Gojo (línea roja), Tengen (medición mensual).
- Antes de escanear los 12 borradores de D-0122 (WEB): agregarles `allowed-tools` en el encabezado.
