# Guía operativa (Gemini, 2026-10-27): qué se usa y qué no

Texto completo: `2026-10-27-guia-operativa-gemini.md`. Es la primera parte de la investigación que Gregory hizo con Gemini Deep Research (seis áreas: finanzas, legal, ventas, operación con el cliente, tecnología y seguridad, vigía). Faltan otras partes.

**Regla:** la investigación es **referencia**, no decisión. Manda lo que Gregory decidió (`docs/bitacora/DECISIONES.md` y `CLAUDE.md`). Todo dato legal o fiscal se confirma con un contador o abogado antes de aplicarlo.

## Se aprovecha
- **Vigía y memoria por proyecto (Investigación 6):** los cinco archivos de memoria, la regla de no marcar una tarea sin prueba, el semáforo y el detector de «muchos cambios, ninguna tarea cerrada». Base del método ALOIO y de Ego (D-0030, D-0038).
- **Propiedad del código (Ley 65-00):** la tecnología base de ALOIO sigue siendo nuestra; el cliente recibe licencia de uso. Para el contrato modelo.
- **Responsabilidad cuando una IA falla:** supervisión humana en lo irreversible, exclusión de fallas de terceros y tope de responsabilidad. Para el contrato modelo (revisar con abogado).
- **Protección de datos (Ley 172-13):** ALOIO como encargado del tratamiento y consentimiento para usar servicios de IA en el exterior.
- **Canales (ENAE 2025, según la fuente citada):** Instagram 86 % y WhatsApp 75,8 % entre las empresas formales que venden por medios digitales; X 6,2 %.
- **Política de permisos de agentes (OWASP):** coincide con la regla de aprobación (D-0018).
- **Gestor de claves, revisión de fallos conocidos (OSV-Scanner, Trivy) y medición de gasto de IA (Langfuse):** candidatos; antes de instalar, la revisión de siempre.
- **Costos de formalización (según la fuente citada):** SRL con capital de RD$100,000 ≈ RD$9,005 en tasas, nombre comercial incluido; marca denominativa ≈ RD$6,930 por clase.

## No se adopta (choca con lo decidido)
- **Todo lo de n8n** (licencia, flujos, respaldos de flujos, comparación con Make y Zapier): ALOIO no usa n8n (D-0029).
- **Precios de paquetes** (500/1,200/2,000 USD) y **mantenimiento** de 99 a 299 USD/mes: los paquetes se definen después de formalizar (D-0011).
- **Diagnóstico:** el descuento «solo si contrata en 15 días» y la «devolución si no hay nada que automatizar» no son política de ALOIO (D-0004).
- **Mantenimiento con «2 horas de ajustes incluidas»:** todo cambio nuevo se cotiza aparte (D-0019).
- **Guiones y mensajes:** traen emojis, exclamaciones, palabras en inglés, presión de tiempo y hablan en singular. No cumplen `CLAUDE.md` §7: se reescriben antes de usar.

## Por confirmar
- **Fechas y tasas de la Ley 30-26** y fecha de la facturación electrónica: la investigación dice 15 de noviembre de 2026 para micro y pequeñas (con 120 días para quien se inscribe nuevo); `estudio/formalizacion.md` citaba el 15 de mayo de 2026. Confirmar con la DGII o un contador.
- **Precios de modelos de IA:** varios no se pudieron confirmar; verificar en las páginas oficiales antes de presupuestar.
