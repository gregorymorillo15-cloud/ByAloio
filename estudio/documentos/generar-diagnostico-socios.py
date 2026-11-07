#!/usr/bin/env python3
"""Arma el informe para los socios sobre el diagnóstico (alcance, tamaño de empresa y precio) y lo convierte a PDF con WeasyPrint.

Uso: python3 generar-diagnostico-socios.py [carpeta-de-salida]
Fuentes: decisiones D-0004, D-0005, D-0009 y D-0189 (WEB); estudio/investigaciones/2026-11-06-kits-diagnostico.md,
2026-11-06-precios-diagnostico-filtro.md; Ley 488-08 modificada por la Ley 187-17 y Resolución MICM 079-2025.
"""
import html, os, sys

def e(s): return html.escape(s)

def tabla(cols, filas, anchos=None):
    anchos = anchos or [None] * len(cols)
    th = "".join(f'<th style="width:{a}">{e(c)}</th>' if a else f"<th>{e(c)}</th>" for c, a in zip(cols, anchos))
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in f) + "</tr>" for f in filas)
    return f'<table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>'

PIE = "ALOIO STUDIOS · El diagnóstico: alcance, tamaño de empresa y precio"

CSS = """
@page { size: Letter; margin: 22mm 20mm 20mm 20mm;
  @bottom-left { content: "%s"; font: 8pt 'Inter', sans-serif; color: #6b7387; }
  @bottom-right { content: counter(page); font: 8pt 'Inter', sans-serif; color: #6b7387; } }
@page :first { margin: 0; @bottom-left { content: none } @bottom-right { content: none } }
* { box-sizing: border-box; }
body { font-family: 'Inter', 'Liberation Sans', sans-serif; color: #2d3142; font-size: 10pt; line-height: 1.55; margin: 0; }
h1, h2, h3 { font-family: 'Lora', 'Liberation Serif', serif; font-weight: 600; color: #2d3142; }
h2 { font-size: 18pt; margin: 0 0 4pt; letter-spacing: -0.01em; }
h3 { font-size: 12.5pt; margin: 12pt 0 4pt; page-break-after: avoid; }
p { margin: 0 0 7pt; text-align: justify; hyphens: auto; }
.eyebrow { font-family: 'Liberation Mono', monospace; font-size: 7pt; letter-spacing: .16em; text-transform: uppercase; color: #4f5d75; margin: 0 0 3pt; text-align: left; }
.chapter { page-break-before: always; }
.lead { font-size: 10.5pt; color: #4f5d75; }
.cover { height: 279mm; padding: 34mm 24mm 22mm; display: flex; flex-direction: column; background: #f5f5f5; }
.cover .brand { font-family: 'Liberation Mono', monospace; letter-spacing: .3em; font-size: 9pt; color: #4f5d75; }
.cover h1 { font-size: 30pt; line-height: 1.1; margin: 28mm 0 6mm; font-weight: 600; }
.cover .sub { font-size: 12.5pt; color: #4f5d75; max-width: 135mm; text-align: left; }
.cover .rule { height: 3px; width: 28mm; background: #bf4520; margin: 8mm 0; }
.cover .meta { margin-top: auto; font-size: 9pt; color: #4f5d75; line-height: 1.7; }
.cover .meta b { color: #2d3142; }
table { width: 100%%; border-collapse: collapse; margin: 6pt 0 10pt; font-size: 8.6pt; page-break-inside: auto; }
thead { display: table-header-group; }
tr { page-break-inside: avoid; }
th { text-align: left; font-weight: 600; font-size: 7.6pt; text-transform: uppercase; letter-spacing: .06em; color: #4f5d75; border-bottom: 1.2pt solid #2d3142; padding: 5pt 6pt; }
td { border-bottom: .5pt solid rgba(45,49,66,.18); padding: 5pt 6pt; vertical-align: top; text-align: left; }
td:first-child { font-weight: 600; }
.box { border: .6pt solid rgba(45,49,66,.25); border-left: 3pt solid #bf4520; background: #fff; padding: 8pt 10pt; margin: 8pt 0 10pt; page-break-inside: avoid; }
.box p:last-child { margin-bottom: 0; }
.nota { font-size: 8.4pt; color: #4f5d75; font-style: italic; }
ul, ol { margin: 0 0 8pt 14pt; padding: 0; } li { margin-bottom: 3pt; }
.fuentes p { font-size: 8.4pt; text-align: left; margin-bottom: 4pt; }
""" % PIE

def build():
    P = [f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>{e(PIE)}</title><style>{CSS}</style></head><body>']

    # Portada
    P.append("""<section class="cover"><div class="brand">ALOIO STUDIOS · BYALOIO</div>
<h1>El diagnóstico: alcance, tamaño de empresa y precio</h1><div class="rule"></div>
<p class="sub">Cómo está organizado hoy el servicio de diagnóstico, qué cambia con las herramientas nuevas, qué dice la ley sobre el tamaño de las empresas y qué opciones de precio tenemos. Documento para decidir entre los socios.</p>
<div class="meta"><b>Fecha:</b> 7 de noviembre de 2026<br><b>Dirigido a:</b> los socios de ALOIO STUDIOS<br><b>Estado:</b> propuesta para decidir; nada de lo que aquí se propone está aplicado todavía<br><b>Fuente:</b> cerebro de ALOIO STUDIOS (repositorio ByAloio) e investigaciones del 6 de noviembre de 2026</div></section>""")

    # 1 Resumen
    P.append("""<section class="chapter"><p class="eyebrow">Capítulo 1</p><h2>Resumen</h2>
<p class="lead">El diagnóstico es la puerta de entrada de la empresa: el cliente paga un monto bajo, recibe un análisis de su negocio y, si contrata, ese monto se le descuenta. Hoy cuesta 50 USD para cualquier empresa. Este documento responde a tres preocupaciones legítimas: que la ley clasifica a las empresas por tamaño, que el precio debería variar según ese tamaño y que 50 USD puede ser poco.</p>
<div class="box"><p><b>Las tres conclusiones principales</b></p><ol>
<li><b>La ley sí clasifica a las empresas por tamaño.</b> La Ley 488-08, modificada por la Ley 187-17, las divide en micro, pequeñas y medianas según el número de trabajadores y las ventas brutas del año. Los montos de ventas se actualizan cada año; los vigentes son los de la Resolución 079-2025 del Ministerio de Industria, Comercio y Mipymes. Es un criterio objetivo y verificable que podemos usar para fijar el precio.</li>
<li><b>50 USD es razonable para una microempresa, pero poco para una pequeña o una mediana.</b> A las tarifas del mercado dominicano, 50 USD pagan entre 45 y 90 minutos de trabajo. Eso alcanza para una microempresa con el trabajo apoyado por herramientas, pero no para una empresa con más personas, áreas y procesos que revisar.</li>
<li><b>Las herramientas nuevas permiten hacer más en menos tiempo.</b> Dos juegos de herramientas recibidos de Divisual Project (los «kits») automatizan la mayor parte del análisis: la revisión de la presencia digital del negocio, un cuestionario sobre cómo trabaja por dentro y el dibujo de sus procesos. Todavía no se han probado con un caso real.</li></ol></div>
<h3>Lo que proponemos</h3>
<ul><li>Fijar el precio del diagnóstico <b>según el tamaño legal</b> de la empresa: 50 USD para la microempresa, 150 USD para la pequeña y 250 USD para la mediana. La gran empresa se cotiza aparte. En todos los casos, el monto se descuenta si el cliente contrata.</li>
<li>Definir por escrito <b>qué incluye</b> el diagnóstico en cada tamaño, para que el trabajo no crezca sin control.</li>
<li>Ofrecer más adelante un <b>servicio aparte de mapa de procesos</b>, con su precio cuando la empresa esté registrada.</li>
<li>Probar primero las herramientas con casos de práctica y con un negocio conocido, para medir el tiempo real antes de cobrar a un desconocido.</li></ul>
<p>El capítulo 9 resume las decisiones que corresponden a los socios.</p></section>""")

    # 2 El diagnóstico hoy
    P.append("""<section class="chapter"><p class="eyebrow">Capítulo 2</p><h2>Cómo está definido hoy el diagnóstico</h2>
<p class="lead">El diagnóstico se definió el 26 de octubre de 2026 y quedó como política firme (decisiones D-0004 y D-0005).</p>"""
    + tabla(["Aspecto", "Lo decidido"], [
        ["Qué es", "Un levantamiento de cómo funciona hoy el negocio del cliente: entrevista, preguntas y revisión de documentos e información de sus procesos."],
        ["Precio", "50 USD, que se descuentan del precio final si el cliente contrata a ALOIO STUDIOS."],
        ["Plazo", "48 horas a partir del levantamiento. Se ajusta según su tamaño y se acuerda con el cliente al empezar."],
        ["Qué recibe el cliente", "El diagnóstico completo con sus hallazgos y una propuesta con el plan de implementación y la cotización, que indica el descuento de los 50 USD."],
        ["Por qué se cobra", "Para proteger el tiempo de la empresa y filtrar a quien solo tiene curiosidad. Es el mismo modelo del electricista que cobra el levantamiento y lo descuenta si lo contratan."],
        ["Cómo se mide", "Un cliente pagado es quien contrata el proyecto completo. Los diagnósticos pagados se cuentan aparte, como señal de interés (D-0009)."],
    ], ["24%", "76%"]) +
    """<h3>Dónde encaja en el negocio</h3>
<p>El diagnóstico no busca ganancia por sí mismo: abre la puerta al proyecto. Los proyectos de la empresa están en un rango de 500 a 2.000 USD, y los precios por paquete se fijarán después de registrar la empresa. La meta comercial es un cliente pagado antes del 25 de noviembre de 2026, tres antes del 24 de enero de 2027 y cinco antes del 26 de abril de 2027.</p>
<h3>El problema que queda abierto</h3>
<p>La definición actual promete mucho por 50 USD (el diagnóstico completo y además una propuesta con cotización) y no distingue entre una microempresa de tres personas y una mediana de cien. Ese es el punto que este documento busca resolver.</p></section>""")

    # 3 Los kits
    P.append("""<section class="chapter"><p class="eyebrow">Capítulo 3</p><h2>Las herramientas nuevas: los kits de Divisual Project</h2>
<p class="lead">Divisual Project, del mentor de inteligencia artificial para empresas conocido como Juanpe, regaló en su comunidad gratuita dos juegos de herramientas para Claude Code. Se revisaron el 6 de noviembre de 2026.</p>"""
    + tabla(["", "Kit de auditoría de negocio", "Kit de diagnóstico de procesos"], [
        ["Qué hace", "Revisa el negocio por fuera (su página web, redes, ficha de Google, reseñas, anuncios activos y competencia) y por dentro, con un cuestionario de 36 preguntas. Cruza las dos partes para encontrar contradicciones, por ejemplo un anuncio que lleva a un WhatsApp que nadie responde.", "Dibuja cada proceso del negocio (ventas, entrega del servicio, cobros, compras) con un estándar internacional de diagramas de procesos, escribe su manual paso a paso y calcula dónde se pierde tiempo."],
        ["Qué aporta el cliente", "Nada para la parte de fuera; unos 10 minutos para el cuestionario.", "Un cuestionario de 30 a 45 minutos sobre cómo trabaja hoy."],
        ["Qué entrega", "Un informe con una nota de su presencia digital (0 a 100), su nivel de organización interna (1 a 5), las horas y el dinero que pierde al mes y un plan de acción.", "Un informe con el mapa de sus procesos, el manual de cada uno y lo que falta por confirmar con el equipo."],
        ["Calidad comprobada", "Método sólido, con reglas: cada nota lleva su evidencia y lo que no se pudo verificar sale como «sin datos».", "Programas reales; su prueba automática funcionó en la revisión."],
        ["Privacidad", "No pide datos de los clientes del negocio y se detiene si los encuentra.", "Igual: no pide datos personales ni contraseñas y se detiene si los encuentra."],
    ], ["16%", "42%", "42%"]) +
    """<h3>Cómo se usarían, en cuatro momentos</h3>
<ol><li><b>Antes de vender.</b> La parte de fuera del kit de auditoría se puede hacer sobre un negocio que nos interese, sin pedirle nada. De ahí sale un hallazgo concreto para el primer contacto. Ningún mensaje sale sin aprobación de los socios.</li>
<li><b>En el diagnóstico pagado.</b> El kit de auditoría completo (fuera y dentro) produce el informe del diagnóstico. En empresas más grandes se suman algunos procesos clave con el kit de procesos.</li>
<li><b>En el proyecto contratado.</b> El kit de procesos documenta cómo trabaja hoy el cliente en los procesos que se van a automatizar. Es el primer paso del método de trabajo de la empresa.</li>
<li><b>Como servicio aparte.</b> El mapa de procesos completo de una empresa (capítulo 8).</li></ol>
<h3>Lo que falta antes de usarlos con clientes</h3>
<ul><li>Adaptarlos a la República Dominicana: están escritos para España (lenguaje, precios en euros, la ley europea de datos en lugar de la Ley 172-13 y documentos de identidad de allá en lugar de la cédula y el RNC).</li>
<li>Ponerles la marca de ALOIO STUDIOS y retirar un permiso demasiado amplio que trae uno de ellos.</li>
<li>Probarlos con los negocios de práctica que traen y con un negocio conocido, para medir el tiempo real.</li></ul>
<div class="box"><p><b>Uso responsable.</b> Los kits se regalaron para usarse con clientes y con la marca propia, pero no traen una licencia escrita. Proponemos usarlos con clientes, no revenderlos ni publicarlos, conservar la nota de su origen y consultar en la comunidad de Divisual Project si adaptarlos para la empresa es aceptable.</p></div></section>""")

    # 4 La ley
    P.append("""<section class="chapter"><p class="eyebrow">Capítulo 4</p><h2>El tamaño de las empresas según la ley</h2>
<p class="lead">La Ley 488-08, modificada por la Ley 187-17 de 2017, clasifica a las micro, pequeñas y medianas empresas (mipymes) por dos criterios: el número de trabajadores y las ventas brutas del año. El Ministerio de Industria, Comercio y Mipymes actualiza cada año los montos de ventas según la inflación.</p>
<h3>Valores vigentes (Resolución 079-2025 del MICM)</h3>"""
    + tabla(["Categoría", "Trabajadores", "Ventas brutas anuales hasta", "Equivalente aproximado en USD"], [
        ["Microempresa de subsistencia", "Hasta 2", "RD$856.459,50", "unos 14.000 USD"],
        ["Microempresa de acumulación", "Hasta 10", "RD$11.419.854,62", "unos 190.000 USD"],
        ["Pequeña empresa", "De 11 a 50", "RD$77.084.018,72", "unos 1,28 millones de USD"],
        ["Mediana empresa", "De 51 a 150", "RD$288.351.329,30", "unos 4,8 millones de USD"],
        ["Gran empresa", "Más de 150", "Más del monto anterior", "—"],
    ], ["30%", "16%", "28%", "26%"]) +
    """<p class="nota">Los equivalentes en dólares son aproximados, a RD$60 por dólar; al cotizar se usa la tasa del día. La división de la microempresa en «de subsistencia» y «de acumulación» viene del Reglamento de Clasificación y Registro de las Mipymes (2019).</p>
<h3>Cómo se clasifica una empresa</h3>
<ul><li><b>Se cumplen los dos criterios a la vez.</b> La ley pide que la empresa cumpla con los dos criterios de tamaño. Si supera el límite de uno, pasa a la categoría siguiente. Por ejemplo, un negocio con 8 trabajadores que vende RD$20 millones al año es pequeña empresa, no micro.</li>
<li><b>La mayoría son micro e informales.</b> Según la Encuesta Nacional de Mipymes del Banco Central y el MICM, el 94,2 % de las unidades son microempresas y el 85,2 % opera de manera informal. Muchos posibles clientes no tendrán un certificado de clasificación.</li>
<li><b>Cómo lo haríamos nosotros.</b> Antes del diagnóstico preguntamos el número de trabajadores y el rango de ventas del año. Si la empresa tiene certificado de clasificación del MICM, se usa ese. Lo que declare el cliente queda escrito en la propuesta del diagnóstico.</li></ul>
<div class="box"><p><b>Conclusión del capítulo.</b> La observación es correcta: la clasificación legal existe, es pública, se actualiza cada año y separa con claridad empresas con necesidades y presupuestos muy distintos. Es una base sólida para escalar el precio y el alcance del diagnóstico.</p></div></section>""")

    # 5 Mercado
    P.append("""<section class="chapter"><p class="eyebrow">Capítulo 5</p><h2>Lo que cobra el mercado</h2>
<p class="lead">Se encargó una investigación sobre precios de consultoría para pymes en la República Dominicana y la región (6 de noviembre de 2026). Cada dato se revisó según la solidez de su fuente.</p>"""
    + tabla(["Dato", "Valor", "Solidez"], [
        ["Consultor independiente en RD, por hora", "28 a 98 USD (RD$1.680 a 5.880)", "Buena: revista dominicana con fecha (Revista Mercado, 2026)"],
        ["Auditoría de presencia digital de una agencia en RD", "RD$15.000 a 60.000 por proyecto", "Referencia: precio publicado por una agencia"],
        ["Manejo de redes de una pyme en RD", "RD$15.000 a 35.000 al mes", "Referencia: precios de agencias"],
        ["Diagnóstico de entrada descontable en Colombia", "Unos 115 USD, se descuenta completo", "Referencia: una consultora, pero es el mismo modelo que el nuestro"],
        ["Diagnóstico con reunión de una hora (recomendación de la investigación para RD)", "150 a 250 USD (RD$9.000 a 15.000)", "Estimación de la investigación"],
        ["Mapa de procesos completo de una pyme (10 a 15 procesos)", "45 a 100 horas de un consultor que lo hace a mano", "Débil: una sola consultora que vende el servicio"],
    ], ["38%", "30%", "32%"]) +
    """<h3>La competencia gratuita</h3>
<p>Existen diagnósticos sin costo para mipymes: la plataforma Chequeo Digital del MICM, los Centros Mipymes con las universidades, el INFOTEP para empresas que cotizan y los portales para pymes de los bancos. Trabajan con lo que el dueño responde y entregan recomendaciones generales. Ninguno revisa la presencia digital real del negocio, dibuja sus procesos ni implementa automatizaciones. Esa es la diferencia que debe mostrar el diagnóstico de ALOIO STUDIOS.</p>
<h3>Lo que significa para nuestro precio</h3>
<p>A las tarifas del mercado, 50 USD pagan entre 45 y 90 minutos de trabajo. Si el diagnóstico de una empresa toma más tiempo, la empresa pierde dinero en cada diagnóstico, aunque lo recupere si el cliente contrata. Con las herramientas, la mayor parte del análisis lo hace la inteligencia artificial; lo que no se reduce es el tiempo de revisión de los socios y las reuniones con el cliente, que crecen con el tamaño de la empresa.</p>
<p class="nota">Dos datos de la investigación no se usan por ser débiles: que el diagnóstico pagado convierte entre el 60 % y el 85 % en proyectos (material de venta de una empresa de Estados Unidos) y que las pymes gastan menos del 1 % en consultoría (no aparece en la fuente oficial).</p></section>""")

    # 6 Alcance por tamaño
    P.append("""<section class="chapter"><p class="eyebrow">Capítulo 6</p><h2>Qué cambia con el tamaño de la empresa</h2>
<p class="lead">Una empresa más grande no solo puede pagar más: requiere más trabajo. Tiene más personas que consultar, más áreas, más procesos y más herramientas. Por eso proponemos que el tamaño defina a la vez el alcance y el precio.</p>"""
    + tabla(["Tamaño legal", "Qué incluye el diagnóstico (propuesta)", "Plazo (propuesta)"], [
        ["Microempresa (subsistencia y acumulación)", "Revisión de la presencia digital; cuestionario de 36 preguntas; informe corto con los 3 problemas principales, las horas perdidas y lo que conviene automatizar. Reunión breve de entrega por llamada.", "48 horas"],
        ["Pequeña empresa", "Todo lo anterior, más el dibujo de 1 o 2 procesos clave con el kit de procesos y una reunión de una hora para validar lo encontrado con el dueño.", "3 días hábiles"],
        ["Mediana empresa", "Todo lo anterior, con respuestas de más de una persona (por ejemplo, gerencia y administración), hasta 4 procesos clave y una reunión de validación con los responsables de área.", "5 días hábiles"],
        ["Gran empresa", "Fuera del diagnóstico estándar: se cotiza según su alcance.", "Se acuerda"],
    ], ["22%", "60%", "18%"]) +
    """<p>En todos los tamaños, la propuesta con cotización se prepara solo si el cliente quiere continuar. Así el diagnóstico se entrega a tiempo y la propuesta recibe el cuidado que merece.</p>
<p class="nota">Los plazos de pequeña y mediana empresa son una propuesta: D-0005 ya permite ajustar las 48 horas según el tamaño, de común acuerdo con el cliente.</p></section>""")

    # 7 Opciones de precio
    P.append("""<section class="chapter"><p class="eyebrow">Capítulo 7</p><h2>Opciones de precio</h2>
<p class="lead">Tres caminos posibles, con lo que gana y lo que arriesga cada uno.</p>"""
    + tabla(["Opción", "En qué consiste", "A favor", "En contra"], [
        ["A. Precio único", "50 USD para cualquier empresa, como hoy.", "Simple de explicar; no hay que preguntar el tamaño.", "Pierde dinero con empresas grandes; puede transmitir poco valor a una pequeña o una mediana; no responde a la diferencia de trabajo."],
        ["B. Precio por tamaño legal (recomendada)", "Micro 50 USD; pequeña 150 USD; mediana 250 USD; gran empresa cotizada. Todo descontable.", "Criterio objetivo, público y respaldado por la ley; el precio sigue al trabajo; los montos están dentro de lo que cobra el mercado.", "Hay que preguntar trabajadores y ventas antes de cobrar; el cliente puede declarar menos para pagar menos."],
        ["C. Precio por alcance", "Precio según el número de procesos o áreas a revisar.", "Muy justo con el trabajo real.", "Difícil de explicar antes de conocer el negocio; el cliente no sabe cuánto pagará hasta que se le pregunta mucho."],
    ], ["17%", "25%", "29%", "29%"]) +
    """<h3>Recomendación: opción B</h3>"""
    + tabla(["Tamaño", "Precio propuesto", "Equivalente aproximado", "Base de la cifra"], [
        ["Microempresa", "50 USD", "RD$3.000", "Se mantiene la política actual; es la mayoría del mercado y conviene no subir la barrera de entrada antes del primer cliente."],
        ["Pequeña empresa", "150 USD", "RD$9.000", "Parte baja del rango recomendado por la investigación para un diagnóstico con reunión de una hora (150 a 250 USD)."],
        ["Mediana empresa", "250 USD", "RD$15.000", "Parte alta de ese rango, por las personas y los procesos adicionales."],
        ["Gran empresa", "Se cotiza", "—", "Su alcance no cabe en un diagnóstico estándar."],
    ], ["20%", "18%", "20%", "42%"]) +
    """<div class="box"><p><b>Sobre la preocupación de que 50 USD es poco.</b> Para una pequeña o una mediana empresa, es cierto: la propuesta lo corrige. Para una microempresa, 50 USD cumple su función, que es filtrar y abrir la puerta al proyecto, y está por debajo del diagnóstico descontable que cobra una consultora en Colombia (unos 115 USD), lo que ayuda mientras la empresa no tiene casos que mostrar. Proponemos revisar los tres montos después de los primeros cinco diagnósticos, con el tiempo real medido.</p></div>
<h3>Cómo evitar que se declare un tamaño menor</h3>
<ul><li>Se pregunta el número de trabajadores, que es más fácil de comprobar que las ventas; si hay certificado de clasificación del MICM, se usa ese.</li>
<li>Lo que el cliente declara queda escrito en la propuesta del diagnóstico.</li>
<li>Si al trabajar aparece que la empresa es de otro tamaño, el alcance se ajusta al monto pagado y se le explica al cliente qué quedó fuera.</li></ul></section>""")

    # 8 Mapa de procesos y flujo
    P.append("""<section class="chapter"><p class="eyebrow">Capítulo 8</p><h2>El mapa de procesos y el recorrido del cliente</h2>
<h3>Servicio aparte: el mapa de procesos</h3>
<p>Con el kit de procesos se puede ofrecer más adelante un servicio propio: el mapa completo de cómo trabaja una empresa, con los diagramas y el manual de cada proceso. La investigación sugiere dos niveles como referencia:</p>"""
    + tabla(["Nivel", "Alcance", "Referencia de la investigación"], [
        ["Esencial", "5 o 6 procesos de la cadena de ingresos (captar, cotizar, vender, entregar, facturar y cobrar), de 2 a 3 semanas.", "650 a 950 USD"],
        ["Integral", "12 a 15 procesos, incluidos compras, inventario, nómina y soporte, de 4 a 6 semanas.", "1.500 a 2.400 USD"],
    ], ["16%", "54%", "30%"]) +
    """<p>Los precios por paquete se fijarán después de registrar la empresa, como ya se decidió. Mientras tanto, el mapa de los procesos que se van a automatizar forma parte de cada proyecto contratado.</p>
<h3>El recorrido del cliente con la propuesta aplicada</h3>
<ol><li><b>Primer contacto.</b> El área Comercial responde y aplica su filtro de preguntas, que suma dos nuevas: cuántas personas trabajan en el negocio y en qué rango están sus ventas del año.</li>
<li><b>Clasificación y precio.</b> Con esas respuestas se ubica a la empresa en su categoría legal y se le informa el precio y el plazo del diagnóstico.</li>
<li><b>Pago.</b> Por enlace de pago o transferencia. Cobrar requiere la intervención de una persona.</li>
<li><b>Diagnóstico.</b> El área de Clientes y entrega aplica los kits según el alcance de su tamaño y prepara el informe.</li>
<li><b>Revisión y entrega.</b> Los socios revisan el informe antes de que salga; se entrega en el plazo acordado.</li>
<li><b>Propuesta.</b> Si el cliente quiere continuar, se prepara la propuesta con su cotización, que descuenta el monto del diagnóstico. Los precios los aprueban los socios.</li></ol>
<p class="nota">Ningún informe, mensaje, precio o cotización sale en nombre de la empresa sin la aprobación de los socios.</p></section>""")

    # 9 Decisiones
    P.append("""<section class="chapter"><p class="eyebrow">Capítulo 9</p><h2>Lo que deciden los socios</h2>"""
    + tabla(["Tema", "Propuesta", "Qué hace falta"], [
        ["Precio por tamaño", "Opción B: micro 50 USD, pequeña 150 USD, mediana 250 USD, gran empresa cotizada; todo descontable.", "Aprobación de ambos socios. Cambia la política del 26 de octubre (D-0004)."],
        ["Alcance y plazos", "Lo que incluye cada tamaño y sus plazos (capítulo 6).", "Aprobación; se ajusta con los primeros casos."],
        ["Dos preguntas nuevas en el filtro", "Número de trabajadores y rango de ventas del año.", "Aprobación del guion de atención."],
        ["Uso de los kits", "Usarlos con clientes, sin revenderlos ni publicarlos, con nota de origen; consultar a Divisual Project.", "Aprobación y la consulta en su comunidad."],
        ["Prueba antes de cobrar", "Casos de práctica y un negocio conocido, sin costo y con su permiso, para medir el tiempo real.", "Elegir el negocio conocido."],
        ["Revisión de precios", "Revisar los tres montos después de los primeros cinco diagnósticos.", "Acordar la fecha."],
        ["Mapa de procesos", "Servicio aparte en dos niveles, con precio después del registro de la empresa.", "Ninguna por ahora."],
    ], ["22%", "46%", "32%"]) +
    """<div class="fuentes"><h3>Fuentes</h3>
<p>Ley 187-17 que modifica la Ley 488-08 sobre mipymes (Gaceta Oficial 10889, 28 de julio de 2017), publicada por el MICM.</p>
<p>Resolución 079-2025 del MICM, que indexa los valores de ventas brutas anuales de las mipymes según el IPC de enero a diciembre de 2025 (presidencia.gob.do).</p>
<p>Superintendencia de Bancos, Informe sobre el financiamiento a las mipymes, abril de 2026 (clasificación vigente).</p>
<p>Banco Central y MICM, Encuesta Nacional de Mipymes (ENMIPYMES), resultados de 2024.</p>
<p>Investigación de mercado de consultoría para pymes en la República Dominicana (Gemini Deep Research, 6 de noviembre de 2026) y su revisión: estudio/investigaciones/2026-11-06-precios-diagnostico-filtro.md.</p>
<p>Revisión de los kits de Divisual Project: estudio/investigaciones/2026-11-06-kits-diagnostico.md.</p>
<p>Cerebro de ALOIO STUDIOS: decisiones D-0004, D-0005, D-0009 y D-0189 (WEB); estudio/servicios-y-precios.md.</p></div></section>""")

    P.append("</body></html>")
    return "".join(P)

if __name__ == "__main__":
    salida = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
    from weasyprint import HTML
    destino = os.path.join(salida, "ALOIO-diagnostico-para-socios.pdf")
    HTML(string=build()).write_pdf(destino)
    print("ok", destino)
