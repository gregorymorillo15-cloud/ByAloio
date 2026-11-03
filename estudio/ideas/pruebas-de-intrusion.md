# Idea a futuro: servicio de pruebas de intrusión autorizadas (Toji)

_Guardada el 2026-11-03 (D-0172). Viene de la revisión de Claude-Red en claude.ai del 2026-11-03 (conversación «Análisis del repositorio Claude-red», que se quedó sin tokens antes de guardar nada)._

## La idea (2026-11-03)
Gregory, al pedir la revisión de Claude-Red: «una herramienta de hacking ético que vale la pena estudiar a ver qué podemos implementar en nuestra empresa por la parte de ciberseguridad y esos servicios». Y después: «solo quiero que nos preparemos para poder brindar el servicio y explicarle bien al cliente los temas de alcance y todo eso».

El servicio: **atacar con permiso los sistemas de un cliente para encontrar sus fallos antes que otro**, con un permiso firmado que dice qué se prueba, cómo y cuándo (el «alcance»), y entregarle un informe con los fallos y cómo cerrarlos.

## Lo decidido (D-0172)
- **Quién:** un agente nuevo, **Toji** (Toji Fushiguro, de Jujutsu Kaisen), dentro de **Seguridad y auditoría**; no se crea departamento nuevo. **Gojo** sigue de revisor con poder de freno (D-0096) y no hace los ataques; **Maki** sigue con la auditoría que solo lee. Quien ataca no es quien revisa (D-0034).
- **Puerta:** Toji no actúa sin el permiso firmado del cliente y su alcance, revisados por Kurapika y aprobados por Gregory (nivel 1).
- **El servicio de auditoría (D-0087) se parte en dos:** (a) auditoría que solo revisa (lo de hoy) y (b) prueba de intrusión autorizada.
- **Semáforo de lo que se puede probar**, aunque el cliente firme (la firma solo autoriza lo que es del cliente):
  - **Verde** (dentro del alcance, sobre lo del cliente): aplicaciones web, API y accesos, búsqueda de información pública, configuración en la nube y contenedores, CI/CD, cifrado, seguridad de IA, informes.
  - **Amarillo** (necesita firma extra o permiso de un tercero): correos de prueba a empleados (Ley 172-13, con permiso de dirección y recursos humanos), nube con ataques activos (aviso al proveedor), lo que se hace después de entrar con datos reales, red interna, móviles, Active Directory, escribir exploits.
  - **Rojo** (fuera): interferir señales inalámbricas (espectro, INDOTEL), atacar paquetes públicos de terceros, y lo de armamento (evadir antivirus, shellcode, keyloggers, servidores de control): poco valor de servicio y mucho riesgo.
- **Sigue siendo idea a futuro** (D-0135 (WEB)): no se escribe la ficha de Toji ni entra ninguna skill hasta que Gregory diga que empieza.

## Piezas necesarias

### Imprescindibles
| # | Pieza | Estado | Qué hay |
| --- | --- | --- | --- |
| 1 | Ficha de Toji, aprobada | falta | Se escribe al empezar; la construye Kakashi con la receta de D-0136 (WEB) y el examen de D-0170 (WEB) |
| 2 | Metodología por técnica (solo las del verde y, en reserva, las del amarillo) | encontrada | Claude-Red (abajo) y, en cola en Gedo Mazo, `web-pentest` y `security-bounty-hunter` de Hermes |
| 3 | Permiso firmado y reglas del trabajo (alcance, horarios, qué no se toca, a quién se avisa) con el semáforo | falta | Kurapika; abogado (Ley 53-07 de crímenes de alta tecnología, Ley 172-13 de datos) |
| 4 | Informe para el cliente (resumen, gravedad de cada fallo con CVSS, pruebas, cómo cerrarlo) | encontrada | `offensive-reporting` de Claude-Red para la skill propia `informe-de-auditoria-aloio` (Gojo, por escribir) |
| 5 | Entorno de pruebas y respaldo antes de tocar producción | falta | Por definir con cada cliente |
| 6 | Precio y alcance del servicio | falta | Como el de la auditoría de seguridad (D-0087), todavía FALTA |

### Deseables
| # | Pieza | Estado | Qué hay |
| --- | --- | --- | --- |
| 7 | Capa defensiva para Gojo (modelar amenazas, manejar fallos, responder a incidentes) | encontrada | En cola de headcount: `threat-modeling`, `vulnerability-management`, `incident-response`, `security-architecture-review` |
| 8 | Lista de revisión rápida para trabajos cortos | encontrada | `offensive-fast-checking` de Claude-Red |
| 9 | Credencial de una persona (eJPT, PNPT u OSCP) o un aliado certificado que firme el trabajo | falta | Una skill no reemplaza a un experto humano |

## Piezas encontradas
- **Claude-Red** (`SnailSploit/claude-red`, v0.3.0, licencia MIT): 79 guías `SKILL.md` en 23 categorías; `install.sh` solo copia archivos de texto. Se copia con nota de origen, como ECC, y solo la metodología (listas de pasos), nunca código de ataque listo para usar. Antes de entrar a Gedo Mazo pasa por SkillSpector (D-0094) y por Gojo. Revisado en claude.ai el 2026-11-03.

## Preguntas abiertas y riesgos
- Doble uso: el mismo conocimiento sirve para atacar sin permiso. Por eso la puerta del permiso firmado y el semáforo van antes que todo.
- En claude.ai la IA se negó dos veces a analizar el repositorio; trabajar con esto puede chocar con los límites de las herramientas de IA. Por eso entra solo metodología y siempre con permiso del cliente.
- Una prueba puede tumbar un sistema del cliente: hace falta seguro de responsabilidad y ventana acordada.

## ¿Sirve a otra idea a futuro?
Sí: la categoría `ai` de Claude-Red (seguridad de IA) es una pieza para **auditoría de agentes de IA** (`auditoria-de-agentes-de-ia.md`, pieza 7).

## Umbral de aviso
Cuando las piezas 1 a 6 estén listas o encontradas y el abogado haya revisado el permiso tipo (pieza 3).
