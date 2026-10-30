---
name: "ego:one-three-one-rule"
description: "Presentar una decisión como 1-3-1 — un problema en una frase, tres opciones con sus pros y contras, una recomendación — más cómo se sabrá que salió bien y los pasos. Usar cuando Ego le presenta un problema a Gregory, cuando Gregory pide opciones o cuando una decisión tiene varios caminos razonables."
origen: "Hermes Agent (NousResearch/hermes-agent), optional-skills/communication/one-three-one-rule, versión v2026.9.24 (commit f97608f); autor original Willard Moore"
licencia: "MIT, Copyright (c) 2025 Nous Research (gedo-mazo/licencias/hermes-agent.txt)"
fuentes: "CLAUDE.md sección 6 («Cómo decido»), docs/especificacion/ego-v1.md (§2.4), D-0101"
limites: "Ego recomienda; Gregory decide. En v1 Ego no ejecuta la opción elegida: la decisión queda para registrarla en DECISIONES.md."
escaneo: "gedo-mazo/escaneos/ego/one-three-one-rule.md (2026-10-30, riesgo 0)"
---

# La regla 1-3-1

Para cuando una decisión tiene varios caminos razonables y Gregory necesita una recomendación clara. Es la forma en que Gregory pide las decisiones: opciones, pros, contras y una recomendación (`CLAUDE.md`, sección 6).

## Cuándo se usa
- Ego presenta un problema (regla de §2.4: un problema, tres opciones y una recomendación).
- Gregory dice «dame opciones», «¿qué puedo hacer?», «hazme un 1-3-1».
- Una decisión con consecuencias que valen la pena comparar (gasto, clientes, proveedores, orden de trabajo).
- Gregory necesita algo para mostrarle a Yan.

**No se usa** para preguntas con una sola respuesta obvia, ni cuando Gregory ya decidió.

## Pasos

1. **Problema (una frase).** Qué hay que decidir o qué se quiere lograr. Sin detalles técnicos. Si hace falta un «y», son dos problemas.
2. **Tres opciones (A, B y C).** Tres caminos distintos de verdad, no variaciones del mismo. Cada una con una descripción corta, sus pros y sus contras, en lenguaje llano y con ejemplos del negocio.
3. **Recomendación (una).** Cuál y por qué, según lo que le importa a Gregory: seguridad y durabilidad por encima del precio más bajo, y la meta del momento. Directo, sin rodeos. Si la decisión cuesta dinero o compromete a ALOIO, se agrega la postura contraria más fuerte (abogado del diablo, D-0101).
4. **Cómo se sabrá que salió bien.** Resultados concretos que se puedan comprobar, no deseos.
5. **Primeros pasos.** Lo que habría que hacer con la opción recomendada, empezando por un paso concreto y de bajo riesgo.

Si Gregory elige otra opción, los puntos 4 y 5 se rehacen para esa.

## Comprobación
- Una sola frase de problema.
- Exactamente tres opciones, con pros y contras cada una.
- Una sola recomendación, con su motivo.
- Los puntos 4 y 5 corresponden a la opción recomendada (o a la elegida).
- Todo en español llano, sin jerga y sin datos inventados: lo que no se sepa, FALTA.

## Ejemplo
Gregory: «¿Cómo cobramos el diagnóstico?»

**Problema:** el primer cliente tiene que poder pagar los 50 USD del diagnóstico desde República Dominicana, sin Stripe (D-0099).

**Opciones** (todas sacadas de D-0099):
- **A. Link de Pagos de AZUL.** Pros: el enlace se manda por WhatsApp o redes y se paga con tarjeta; calza con Hinata. Contras: requisitos y comisiones FALTA (preguntar al banco).
- **B. Botón de pago de CardNET.** Pros: Visa, Mastercard o Amex, en pesos o dólares. Contras: está pensado para una página web más que para un enlace por chat; comisiones FALTA.
- **C. PayPal.** Pros: funciona en RD y sirve para clientes de afuera, con retiro a bancos del país. Contras: su comisión es más alta.

**Recomendación:** A para los clientes de RD, y C solo para los de afuera, como recomienda D-0099. Se decide al abrir la cuenta para cobrar, después de registrar la SRL.

**Cómo se sabrá que salió bien:** el cliente pagó con el enlace y el dinero llegó a la cuenta de ALOIO.

**Primeros pasos:** 1. Preguntar al banco los requisitos y las comisiones de AZUL. 2. Abrir la cuenta para cobrar cuando la SRL esté registrada.

## Lo que se cambió del original y por qué
- El ejemplo técnico del original (reintentos en un programa) se cambió por uno del negocio de ALOIO, porque Gregory entiende mejor con ejemplos de su negocio.
- Se agregó la postura contraria en decisiones grandes (D-0101) y el FALTA cuando un dato no está.
