#!/usr/bin/env python3
"""Arma el documento de la empresa (HTML para imprimir a PDF) con los diagramas por cargos."""
import html, sys
sys.path.insert(0, "/home/claude/aloio-diagramas")
import generar_cargos as g

def e(s): return html.escape(s)

def tabla(cols, filas, anchos=None):
    th = "".join(f'<th style="width:{a}">{e(c)}</th>' if anchos else f"<th>{e(c)}</th>" for c, a in zip(cols, anchos or [None]*len(cols)))
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in f) + "</tr>" for f in filas)
    return f'<table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>'

def area(titulo, direccion, mision, filas, nota=None):
    out = f'<div class="area"><p class="eyebrow">{e(direccion)}</p><h3>{e(titulo)}</h3><p class="mision">{mision}</p>'
    out += tabla(["Cargo", "Función principal", "Responsabilidades"], filas, ["20%", "30%", "50%"])
    if nota: out += f'<p class="nota">{nota}</p>'
    return out + "</div>"

AREAS = [
 ("Comercial y marca", "Dirección de Negocios",
  "Atraer prospectos, filtrarlos y convertirlos en clientes, cuidando la voz y la imagen de la empresa. Su meta coincide con la de la empresa: un cliente pagado antes del 25 de noviembre de 2026, tres antes del 24 de enero de 2027 y cinco antes del 26 de abril de 2027.",
  [["Jefe del área", "Garantizar que todo lo que el área presenta a la dirección esté bien hecho, con la voz de la empresa y sin riesgos.", "Revisa desde cero el trabajo de su equipo y lo devuelve con la corrección; consolida el lote diario; informa el avance de la meta comercial."],
   ["Recepción", "Atender de inmediato a quien escribe a la empresa y dejar pasar solo a quien tiene una necesidad real.", "Responde las 24 horas en el chat del sitio y en WhatsApp Business dentro de un guion aprobado; aplica un filtro de cuatro preguntas; clasifica cada conversación; traslada a una persona lo que excede el guion, entre las 8:00 a. m. y las 10:00 p. m."],
   ["Ventas", "Convertir prospectos en diagnósticos pagados, y diagnósticos en clientes.", "Construye y prioriza la lista de prospectos; prepara el primer contacto y el seguimiento; responde objeciones aprobadas; registra cada contacto en el registro único de la empresa."],
   ["Contenido", "Mostrar el trabajo de la empresa para que los clientes lleguen por sí mismos.", "Propone el calendario y redacta publicaciones y guiones de video para Instagram, TikTok y YouTube; convierte cada capacidad demostrada en una pieza que la muestra funcionando; cuida el posicionamiento en buscadores."],
   ["Investigación de mercado", "Indicar dónde están los negocios que necesitan lo que la empresa ya sabe construir.", "Cruza capacidades con tipos de negocio; estudia a la competencia; propone nichos y mide cuáles producen clientes."]]),
 ("Clientes y entrega", "Dirección de Negocios",
  "Cumplir lo que se vendió: entender el negocio del cliente antes de implementar, proponer una solución segura y duradera, y acompañar al cliente hasta y después de la entrega.",
  [["Jefe del área", "Asegurar que cada cliente reciba lo prometido en la fecha de compromiso.", "Revisa diagnósticos, propuestas y avisos; vigila las fechas de todos los proyectos; mide después de entregar si el proyecto produjo el beneficio prometido."],
   ["Diagnóstico", "Comprender cómo funciona hoy el negocio del cliente y dónde pierde tiempo o dinero.", "Prepara la entrevista y la lista de documentos; mapea los procesos actuales; identifica qué tareas conviene automatizar; entrega el informe en 48 horas a partir de la entrevista."],
   ["Propuestas", "Convertir el diagnóstico en un plan que el cliente entienda y pueda aprobar.", "Diseña opciones que se ajustan al presupuesto; define fases con criterios de aceptación y cronograma; deja la cotización para que la dirección fije los precios."],
   ["Seguimiento de entrega", "Mantener al cliente informado y tratar con justicia lo que pide después de la entrega.", "Envía avisos de avance aprobados; distingue entre arreglo (falla cubierta) y cambio nuevo (se cotiza); prepara el informe mensual de resultados."],
   ["Soporte", "Atender a los usuarios de los productos propios, empezando por ADJUDICADO.", "Clasifica cada caso; responde dudas de uso; investiga las fallas con acceso de solo lectura y entrega a Construcción un informe que permite reproducirlas."]]),
 ("Construcción", "Dirección de Desarrollo",
  "Construir el software de la central, de los productos propios y de los proyectos de clientes. Trabaja con Claude Code desde la computadora del fundador; ningún agente se revisa a sí mismo.",
  [["Jefe del área", "Garantizar que todo código que llegue a la dirección esté comprobado y bien hecho, en cualquier proyecto y lenguaje.", "Reparte el trabajo de cada sesión; revisa desde cero lo entregado; conduce el ciclo de cada fase con dos aprobaciones de la dirección (el plan y la subida); asigna los hallazgos de seguridad."]],
  "El jefe dirige a quince agentes especializados, detallados en la tabla siguiente."),
 ("Desmonte", "Dirección de Desarrollo",
  "Entender cualquier herramienta (código abierto, aplicaciones de escritorio, páginas web o programas compilados) y rehacer lo que la empresa necesite como tecnología propia, siempre con una revisión previa de su licencia.",
  [["Jefe del área", "Decidir qué se desmonta, con qué alcance y por qué camino legal.", "Solicita la revisión de licencia; elige entre tomar código con nota de origen, reconstruir sin ver el original o estudiar solo el comportamiento; entrega a Construcción la especificación y las pruebas."],
   ["Desmontador", "Explicar por escrito, con evidencia, qué hace una herramienta y cómo.", "Estudia la herramienta con técnicas de ingeniería inversa; escribe la especificación de entradas, salidas, reglas y límites; marca lo que no pudo confirmar."],
   ["Comparador", "Comprobar que lo nuevo hace lo mismo que la herramienta original, o más.", "Prepara pruebas de equivalencia; las corre contra la herramienta original y contra la nueva; compara también velocidad y costo."]]),
 ("Finanzas", "Dirección de Control y Operaciones",
  "Mantener cuentas exactas: cuánto entra, cuánto sale y qué vence, con números calculados por el sistema y sin sorpresas fiscales. Prepara; nunca paga, cobra ni presenta por su cuenta.",
  [["Jefe del área", "Que la dirección conozca en todo momento la situación financiera de la empresa.", "Cierra y cuadra cada mes; avisa vencimientos de servidores, dominios y declaraciones; controla el tope de gasto en inteligencia artificial; informa el resultado por línea de negocio."],
   ["Contador", "Registrar cada ingreso y gasto, bien clasificado y con su respaldo.", "Lee las facturas recibidas y verifica el RNC; prepara las facturas de venta; separa las cuentas por línea de negocio; calcula el costo por cliente."],
   ["Impuestos", "Tener cada declaración lista y a tiempo, para revisión del contador profesional.", "Lleva el calendario fiscal; prepara declaraciones y reportes de la DGII; sigue la facturación electrónica y los cambios de ley con su fuente."]]),
 ("Legal y registro", "Dirección de Control y Operaciones",
  "Que la empresa exista legalmente, proteja lo que crea y firme solo lo que puede cumplir. Todo documento legal pasa por un abogado antes de firmarse.",
  [["Jefe del área", "Proteger a la empresa en lo legal y hacer cumplir sus condiciones.", "Revisa propiedad intelectual, protección de datos (Ley 172-13) y contratos; lleva los temas pendientes con el abogado; puede detener cualquier trabajo con un problema legal grave."],
   ["Formalización", "Llevar a ALOIO STUDIOS de «nada registrado» a una SRL operativa.", "Prepara los trámites de nombre comercial, registro mercantil, RNC, marca y facturación electrónica, con costos y plazos de fuente oficial."],
   ["Contratos", "Que cada acuerdo quede escrito y proteja por igual al cliente y a la empresa.", "Prepara el contrato modelo con el abogado; arma cada contrato desde la propuesta aprobada; revisa las licencias antes de cada desmonte."]]),
 ("Seguridad y auditoría", "Dirección de Control y Operaciones",
  "Que ningún fallo de seguridad de la empresa, de sus productos o de sus clientes quede abierto sin que alguien lo sepa y lo atienda. Quien construye no se audita a sí mismo.",
  [["Jefe del área", "Llevar el registro único de hallazgos hasta su cierre.", "Revisa los informes del Auditor y los avisos de la Guardia; pasa a Construcción lo que hay que arreglar y comprueba el cierre; define el calendario de auditorías; puede detener cualquier trabajo con un riesgo grave."],
   ["Auditor", "Encontrar los fallos que se pueden aprovechar de verdad, con pruebas.", "Ejecuta auditorías completas en seis fases sobre la central, los productos y los proyectos de clientes; revisa dependencias y herramientas de agentes; audita antes de cada lanzamiento."],
   ["Guardia de operación", "Proteger la central encendida a toda hora.", "Vigila accesos, llaves por vencer o expuestas, dependencias con fallos conocidos y los resultados de las pruebas automáticas; revisa cada mes las habilidades instaladas."]]),
 ("Estudio y método", "Dirección de Control y Operaciones",
  "Que la empresa mejore con práctica diaria: un método claro, un cerebro al día y una biblioteca que solo crece con lo que ya se probó.",
  [["Jefe del área", "Custodiar el método de trabajo y la biblioteca de habilidades.", "Revisa toda habilidad nueva con un escaneo de seguridad antes de admitirla; mide cada mes la calidad de los agentes de toda la empresa; propone mejoras al método."],
   ["Investigador", "Traer lo mejor que existe afuera, ya filtrado contra lo decidido.", "Investiga herramientas y técnicas; prepara y filtra investigaciones profundas; vigila las novedades de las fuentes de la biblioteca."],
   ["Memoria del cerebro", "Que el cerebro diga siempre la verdad de hoy.", "Lleva cada decisión al documento que corresponde; mantiene el glosario de la empresa; revisa cada semana que no haya datos repetidos o contradictorios."]]),
]

ANBU = [
 ("1", "Planificador", "Convierte cada tarea en un plan por pasos con su criterio de terminado, y somete el plan a preguntas antes de programar."),
 ("2", "Arquitecto", "Define las piezas, sus contratos y cómo se conectan; deja cada decisión de arquitectura escrita con su justificación."),
 ("3", "Explorador", "Lee un repositorio antes de tocarlo: mapa del código, estilo heredado y lecciones de lo ya hecho."),
 ("4", "Guía de pruebas", "Escribe primero las pruebas, ata cada requisito a una prueba numerada y vigila que nada se rompa río abajo."),
 ("5", "Revisor de Python", "Revisa el código en Python: patrones, manejo de errores y lectura de textos."),
 ("6", "Revisor de FastAPI", "Revisa las interfaces de programación: rutas, validación y respuestas."),
 ("7", "Revisor web", "Revisa React, TypeScript y NestJS, y la calidad de las pantallas: accesibilidad, diseño y rendimiento."),
 ("8", "Revisor de base de datos", "Revisa tablas, consultas, migraciones y caché."),
 ("9", "Revisor de seguridad", "Revisa cada cambio que toca datos, accesos, dinero o herramientas de agentes, y el diseño antes de construirlo."),
 ("10", "Cazador de fallas silenciosas", "Busca errores que no avisan: excepciones ignoradas, ciclos que no terminan, datos que se pierden."),
 ("11", "Simplificador", "Elimina lo que sobra sin cambiar el comportamiento del código."),
 ("12", "Resolvedor de errores", "Repara compilaciones y entornos rotos buscando primero la causa de fondo."),
 ("13", "Probador web", "Prueba las pantallas de punta a punta como un usuario, verifica cada publicación y graba demostraciones."),
 ("14", "Especialista SEO", "Cuida que las páginas públicas se encuentren en buscadores y en las respuestas de asistentes de IA, y que conviertan visitas en contactos."),
 ("15", "Documentador", "Mantiene al día la documentación y la bitácora de cada proyecto."),
]

CSS = """
@page { size: Letter; margin: 22mm 20mm 20mm 20mm;
  @bottom-left { content: "ALOIO STUDIOS · Documentación de la empresa"; font: 8pt 'Inter', sans-serif; color: #6b7387; }
  @bottom-right { content: counter(page); font: 8pt 'Inter', sans-serif; color: #6b7387; } }
@page :first { margin: 0; @bottom-left { content: none } @bottom-right { content: none } }
* { box-sizing: border-box; }
body { font-family: 'Inter', 'Liberation Sans', sans-serif; color: #2d3142; font-size: 10pt; line-height: 1.55; margin: 0; }
h1, h2, h3 { font-family: 'Lora', 'Liberation Serif', serif; font-weight: 600; color: #2d3142; }
h2 { font-size: 18pt; margin: 0 0 4pt; letter-spacing: -0.01em; }
h3 { font-size: 13pt; margin: 2pt 0 4pt; }
p { margin: 0 0 7pt; text-align: justify; hyphens: auto; }
.eyebrow { font-family: 'Liberation Mono', monospace; font-size: 7pt; letter-spacing: .16em; text-transform: uppercase; color: #4f5d75; margin: 0 0 3pt; text-align: left; }
.chapter { page-break-before: always; }
.chapter > .eyebrow { margin-top: 0; }
.lead { font-size: 10.5pt; color: #4f5d75; }
.cover { height: 279mm; padding: 34mm 24mm 22mm; display: flex; flex-direction: column; background: #f5f5f5; }
.cover .brand { font-family: 'Liberation Mono', monospace; letter-spacing: .3em; font-size: 9pt; color: #4f5d75; }
.cover h1 { font-size: 34pt; line-height: 1.08; margin: 28mm 0 6mm; font-weight: 600; }
.cover .sub { font-size: 13pt; color: #4f5d75; max-width: 120mm; text-align: left; }
.cover .rule { height: 3px; width: 28mm; background: #bf4520; margin: 8mm 0; }
.cover .meta { margin-top: auto; font-size: 9pt; color: #4f5d75; line-height: 1.7; }
.cover .meta b { color: #2d3142; }
table { width: 100%; border-collapse: collapse; margin: 6pt 0 10pt; font-size: 8.6pt; page-break-inside: auto; }
thead { display: table-header-group; }
tr { page-break-inside: avoid; }
th { text-align: left; font-weight: 600; font-size: 7.6pt; text-transform: uppercase; letter-spacing: .06em; color: #4f5d75; border-bottom: 1.2pt solid #2d3142; padding: 5pt 6pt; }
td { border-bottom: .5pt solid rgba(45,49,66,.18); padding: 5pt 6pt; vertical-align: top; text-align: left; }
td:first-child { font-weight: 600; }
.area { margin: 14pt 0 6pt; page-break-inside: avoid; }
.area h3 { page-break-after: avoid; }
.mision { color: #4f5d75; }
.nota { font-size: 8.6pt; color: #4f5d75; font-style: italic; }
.fig { margin: 8pt 0 6pt; page-break-inside: avoid; }
.fig svg { width: 100%; height: auto; min-width: 0 !important; display: block; }
.fig.narrow svg { width: 74%; margin: 0 auto; }
@page land { size: Letter landscape; margin: 16mm 18mm 16mm 18mm; @bottom-left { content: "ALOIO STUDIOS · Documentación de la empresa"; font: 8pt 'Inter', sans-serif; color: #6b7387; } @bottom-right { content: counter(page); font: 8pt 'Inter', sans-serif; color: #6b7387; } }
.landscape { page: land; }
.landscape .fig svg { width: 84%; margin: 0 auto; }
.landscape table { font-size: 8pt; margin-top: 4pt; } .landscape td, .landscape th { padding: 3pt 6pt; }
.figcap { font-size: 8pt; color: #4f5d75; margin-top: 3pt; text-align: left; }
.box { border: .6pt solid rgba(45,49,66,.25); border-left: 3pt solid #bf4520; background: #fff; padding: 8pt 10pt; margin: 8pt 0 10pt; page-break-inside: avoid; }
.box p:last-child { margin-bottom: 0; }
ul { margin: 0 0 8pt 14pt; padding: 0; } li { margin-bottom: 2pt; }
.cols { display: grid; grid-template-columns: 1fr 1fr; gap: 10pt; }
.toc { margin-top: 6pt; } .toc div { display: flex; justify-content: space-between; border-bottom: .5pt dotted rgba(45,49,66,.3); padding: 3pt 0; }
"""

def fig(svg, cap, narrow=False):
    return f'<div class="fig{" narrow" if narrow else ""}">{svg}<p class="figcap">{cap}</p></div>'

def build():
    P = []
    P.append(f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>ALOIO STUDIOS · Documentación de la empresa</title><style>{CSS}</style></head><body>""")
    # Portada
    P.append("""<section class="cover"><div class="brand">ALOIO STUDIOS · BYALOIO</div>
<h1>Documentación de la empresa</h1><div class="rule"></div>
<p class="sub">Modelo de operación, estructura organizacional y sistema de agentes. Diseño aprobado en la etapa cero, para revisión de los socios.</p>
<div class="meta"><b>Fecha:</b> 30 de octubre de 2026<br><b>Versión:</b> 1.0, etapa cero<br><b>Estado:</b> diseño aprobado «por ahora»; nada de lo descrito está construido todavía<br><b>Preparado para:</b> los socios de ALOIO STUDIOS</div></section>""")
    # Índice
    P.append("""<section class="chapter"><p class="eyebrow">Contenido</p><h2>Índice</h2><div class="toc">
<div><span>1. Resumen ejecutivo</span></div><div><span>2. La empresa</span></div><div><span>3. Modelo de operación</span></div>
<div><span>4. Arquitectura del sistema</span></div><div><span>5. Estructura organizacional</span></div><div><span>6. Áreas, agentes y funciones</span></div>
<div><span>7. Proceso de atención al cliente</span></div><div><span>8. Gobierno y aprobaciones</span></div><div><span>9. Base de conocimiento y habilidades</span></div>
<div><span>10. Estado actual y hoja de ruta</span></div><div><span>11. Temas para decidir entre los socios</span></div></div>
<p style="margin-top:14pt" class="lead">Este documento describe a ALOIO STUDIOS tal como quedará una vez construida. Recoge las decisiones tomadas durante la etapa cero (registradas en el cerebro de la empresa como D-0001 a D-0106) y las presenta de forma ordenada para su revisión.</p></section>""")
    # 1 Resumen
    P.append("""<section class="chapter"><p class="eyebrow">Capítulo 1</p><h2>Resumen ejecutivo</h2>
<p class="lead">ALOIO STUDIOS es un estudio de automatización de procesos con sede en la República Dominicana. Diseña e implementa soluciones a la medida para pequeñas y medianas empresas de la República Dominicana y Latinoamérica, con código propio e inteligencia artificial.</p>
<p>Su rasgo distintivo es que la propia empresa opera mediante agentes de inteligencia artificial. Un agente central coordina a cuarenta y un agentes especializados, organizados en tres direcciones y ocho departamentos, bajo la dirección de los socios. Los agentes investigan, redactan, construyen y revisan; las decisiones que comprometen dinero, la imagen de la empresa o acuerdos con terceros siempre se someten a aprobación humana.</p>
<p>Este modelo cumple dos propósitos. Hacia adentro, permite operar con un equipo humano mínimo y un presupuesto inicial menor de 500 USD. Hacia afuera, convierte a la empresa en su propio portafolio: el cliente puede ver funcionando el tipo de automatización que se le ofrece.</p>
<div class="box"><p><b>Cifras clave del diseño.</b> 1 agente central · 3 direcciones · 8 departamentos · 41 agentes especializados · 3 niveles de aprobación · 6 paquetes de servicio · meta de 1, 3 y 5 clientes pagados en 1, 3 y 6 meses.</p></div>
<p>La empresa se encuentra en la <b>etapa cero</b>: la fase en la que se planifica y diseña todo antes de programar. La estructura, las funciones de cada agente, las reglas de aprobación y la oferta comercial ya están definidas. El siguiente paso es la construcción del agente central y de la biblioteca de habilidades.</p></section>""")
    # 2 Empresa
    P.append("""<section class="chapter"><p class="eyebrow">Capítulo 2</p><h2>La empresa</h2>
<h3>Identidad</h3>
<p><b>ALOIO STUDIOS</b> es el nombre de la empresa. Sus soluciones llevan la firma <b>ByAloio</b> («J-ROD by Aloio», «ADJUDICADO APP, by Aloio»), que predomina en la comunicación pública, siempre aclarando que se trata de ALOIO STUDIOS. La empresa se constituirá como sociedad de responsabilidad limitada (SRL), con una participación de 90 % y 10 % entre sus dos socios (D-0028).</p>
<h3>Propuesta de valor</h3>
<p>ALOIO prioriza la <b>seguridad y la durabilidad</b> de la solución por encima del precio más bajo. Antes de implementar cualquier cambio, estudia cómo funciona hoy el negocio del cliente para que la solución no cree un problema nuevo. Esta política se materializa en un diagnóstico pagado de 50 USD, que se descuenta del precio final si el cliente contrata.</p>
<h3>Servicios</h3>
<ul><li>Automatización de procesos con código propio.</li><li>Páginas de aterrizaje y presencia web.</li><li>Creación y gestión de contenido con inteligencia artificial.</li><li>Agentes de inteligencia artificial y asistentes conversacionales.</li><li>Auditoría de seguridad y desmonte de herramientas (servicios definidos el 29 de octubre de 2026).</li></ul>
<h3>Paquetes de servicio</h3>""" + tabla(["Paquete", "Qué resuelve", "Origen"], [
     ["Factura que sale sola", "Cumplir con la facturación electrónica (e-CF) sin facturar a mano.", "Capacidad desarrollada en ADJUDICADO"],
     ["Filtro de clientes", "Que al WhatsApp del negocio solo lleguen clientes con intención de compra.", "Primer caso resuelto para un cliente"],
     ["Recepcionista con voz", "No perder llamadas ni mensajes, de día o de noche.", "Recepción de ALOIO, una vez probada"],
     ["Comenta y recibe", "Convertir comentarios de Instagram en contactos.", "Sistema propio, una vez probado"],
     ["Videos que se hacen solos", "Contenido constante para redes sin depender de un editor.", "Reels Studio"],
     ["Asistente con el saber de tu empresa", "Que empleados y clientes consulten manuales, precios y procesos.", "Nuevo, por demostrar"]], ["26%", "46%", "28%"]) + """
<p>Todos los paquetes comienzan con el diagnóstico e incluyen un informe mensual de resultados. Los precios se definirán después de registrar la empresa (D-0105).</p>
<h3>Cliente ideal y metas</h3>
<p>Pequeñas y medianas empresas de la República Dominicana y Latinoamérica que deseen automatizar procesos, crear software o implementar inteligencia artificial. La empresa no excluye sectores de antemano: cada prospecto se evalúa y, si no se acepta, se registra el motivo. Las metas de los primeros seis meses son <b>un cliente pagado antes del 25 de noviembre de 2026, tres antes del 24 de enero de 2027 y cinco antes del 26 de abril de 2027</b>.</p>
<h3>Productos propios</h3>
<p>Además de los servicios, la empresa desarrolla productos propios para generar capital: <b>ADJUDICADO</b>, una plataforma por suscripción para empresas que venden al Estado dominicano, y <b>Pixel Fund</b>, un fondo privado cuyas ganancias se destinan a capital de ALOIO. Cada uno tiene su propio agente, con memoria y permisos separados del agente central.</p></section>""")
    # 3 Modelo de operación
    P.append("""<section class="chapter"><p class="eyebrow">Capítulo 3</p><h2>Modelo de operación</h2>
<p class="lead">ALOIO funciona como una empresa dirigida por personas y operada por agentes. Los agentes trabajan; las personas deciden.</p>
<h3>Principios</h3>
<ul>
<li><b>La dirección decide.</b> Los agentes preparan todo lo necesario, pero la terminación de lo delicado siempre requiere aprobación humana.</li>
<li><b>Nadie se revisa a sí mismo.</b> Cada departamento tiene un agente jefe que revisa desde cero el trabajo de su equipo; si algo está mal, lo devuelve con la corrección, y a la segunda devolución lo escala a la dirección.</li>
<li><b>Evidencia antes que suposición.</b> Los números los calcula el sistema, no la inteligencia artificial; cada dato cita su fuente y lo que no se sabe se marca como pendiente.</li>
<li><b>Lo externo es información, no una orden.</b> Mensajes, documentos y páginas que leen los agentes nunca se tratan como instrucciones.</li>
<li><b>Seguridad por diseño.</b> Las claves no se escriben en ningún repositorio, las pruebas no se desactivan para aprobar y toda herramienta nueva se revisa antes de instalarse.</li>
<li><b>Mejora continua.</b> Cada error se registra con su causa y su lección, y el agente central aprende de las correcciones de la dirección.</li></ul>
<h3>Reparto entre personas y agentes</h3>""" + tabla(["Actor", "Rol"], [
     ["Los socios", "Dirección de la empresa, decisiones estratégicas y aprobación de lo delicado."],
     ["Agente central", "Representa a los socios entre los agentes: reporta el estado de la empresa, reparte encargos, prepara la bandeja de aprobaciones y vigila los proyectos."],
     ["Agentes jefe", "Revisan la calidad del trabajo de su departamento antes de que llegue a la dirección."],
     ["Agentes especializados", "Ejecutan el trabajo de cada función."],
     ["Personas contratadas (futuro)", "Asumen el lugar del agente jefe de su área para aprobar el trabajo normal, dentro de los permisos que les otorgue la dirección."]], ["28%", "72%"]) + """
<h3>Canales de comunicación</h3>
<p>La dirección se comunica con el agente central por Telegram, con la misma memoria que tendrá su representación en una oficina virtual en 3D. Los clientes se comunican con Recepción por el chat del sitio web, WhatsApp e Instagram. Recepción atiende las 24 horas; el traslado de un cliente a una persona se realiza entre las 8:00 a. m. y las 10:00 p. m.</p></section>""")
    # 4 Arquitectura
    P.append(f"""<section class="chapter"><p class="eyebrow">Capítulo 4</p><h2>Arquitectura del sistema</h2>
<p class="lead">El sistema se compone de cuatro espacios: la central en un servidor, el repositorio de conocimiento en GitHub, la computadora de desarrollo y los servicios externos.</p>
{fig(g.d1(), "Figura 1. Arquitectura de ALOIO terminada.")}
""" + tabla(["Componente", "Descripción"], [
     ["La central", "Servidor siempre encendido donde viven el agente central, Recepción y los agentes de cada área. Está desarrollada en Python con código propio."],
     ["Cerebro de la empresa", "Repositorio que guarda reglas, metas, decisiones, métodos y la biblioteca de habilidades. El agente central lo consulta mediante un índice y responde citando la fuente."],
     ["Repositorios de proyectos", "Cada producto y cada proyecto de cliente tiene el suyo. Al subir cambios, cada proyecto informa su estado al cerebro de forma automática."],
     ["Equipo de construcción", "Agentes que trabajan con Claude Code desde la computadora del fundador, solo cuando se abre una sesión de desarrollo."],
     ["Inteligencia artificial", "Claude, de Anthropic, por interfaz de programación, con un tope de gasto de 50 USD mensuales para el agente central y 20 USD para la voz. Al llegar al tope, el sistema sigue operando sin IA."]], ["28%", "72%"]) + "</section>")
    # 5 Estructura
    P.append(f"""<section class="chapter"><p class="eyebrow">Capítulo 5</p><h2>Estructura organizacional</h2>
<p class="lead">El agente central coordina tres direcciones, que agrupan ocho departamentos. Cada departamento tiene un agente jefe.</p>
{fig(g.d2(), "Figura 2. Organigrama de ALOIO.")}
""" + tabla(["Dirección", "Departamentos", "Propósito"], [
     ["Dirección de Negocios", "Comercial y marca · Clientes y entrega", "Atraer, convertir y atender a los clientes, desde el primer contacto hasta después de la entrega."],
     ["Dirección de Desarrollo", "Construcción · Desmonte", "Construir el software de la empresa, de sus productos y de sus clientes, y rehacer herramientas como tecnología propia."],
     ["Dirección de Control y Operaciones", "Finanzas · Legal y registro · Seguridad y auditoría · Estudio y método", "Controlar el dinero, el cumplimiento legal y la seguridad, y mejorar el método de trabajo."]], ["26%", "32%", "42%"]) + """
<p>Las direcciones ordenan la estructura; por ahora no tienen un agente propio al frente, y el agente central coordina directamente a los ocho jefes (D-0106). Los jefes de Seguridad y de Legal tienen <b>poder de freno</b>: pueden detener el trabajo de cualquier departamento ante un problema grave, y solo la dirección puede reanudarlo.</p></section>""")
    # 6 Áreas
    P.append("""<section class="chapter"><p class="eyebrow">Capítulo 6</p><h2>Áreas, agentes y funciones</h2>
<p class="lead">Descripción de cada departamento, con sus agentes y funciones. Cada agente cuenta además con una ficha completa (permisos, nivel de aprobación de cada acción, criterios de revisión, límites, indicadores y tabla de tareas) en el cerebro de la empresa.</p>""")
    P.append("""<div class="area"><p class="eyebrow">Dirección general</p><h3>Agente central</h3>
<p class="mision">Representa a los socios entre los agentes. Es la puerta única: la dirección le solicita información o le encarga trabajo, y él lo distribuye.</p>""" + tabla(["Especialidad", "Descripción"], [
     ["Despachador de encargos", "Interpreta lo que se le pide, aun por nota de voz o fotografía, lo asigna al área correcta y lo sigue hasta que vuelve terminado."],
     ["Lote y bandeja", "Reúne el trabajo de los jefes y lo presenta en un solo lote diario a las 6:30 a. m.; lo delicado llega aparte, al momento."],
     ["Árbitro entre áreas", "Cuando dos áreas discrepan o se ejerce el poder de freno, presenta ambas posturas a la dirección sin decidir por ella."],
     ["Abogado del diablo", "Antes de una decisión importante, expone sus supuestos, los argumentos en contra y lo que tendría que cumplirse para que funcione."],
     ["Guardián de la meta", "Cada semana identifica el principal obstáculo para la meta vigente y la acción de mayor impacto contra él."],
     ["Memoria de la dirección", "Aprende cómo comunica y decide la dirección, y consulta las conversaciones pasadas."],
     ["Respuestas con fuente", "Responde desde el cerebro de la empresa e indica de dónde proviene cada dato."]], ["28%", "72%"]) + "</div>")
    for titulo, direccion, mision, filas, *rest in AREAS:
        P.append(area(titulo, direccion, mision, filas, rest[0] if rest else None))
        if titulo == "Construcción":
            P.append('<p class="eyebrow" style="page-break-before:always">Agentes especializados de Construcción</p>' + tabla(["N.º", "Cargo", "Función"], [[a, b, c] for a, b, c in ANBU], ["7%", "25%", "68%"]))
    P.append("</section>")
    # 7 Proceso cliente
    P.append(f"""<section class="chapter landscape"><p class="eyebrow">Capítulo 7</p><h2>Proceso de atención al cliente</h2>
<p class="lead">El recorrido de un cliente tiene seis etapas. La línea de visibilidad separa lo que el cliente percibe del trabajo interno de los agentes.</p>
{fig(g.d3(), "Figura 3. Recorrido de un cliente por ALOIO.")}
""" + tabla(["Etapa", "Descripción"], [
     ["Descubre", "El prospecto conoce a la empresa por su contenido; al comentar una palabra en Instagram recibe una guía y queda registrado como contacto."],
     ["Pregunta", "Recepción responde, aplica el filtro y traslada a Ventas solo a quienes tienen una necesidad real y disposición a invertir."],
     ["Diagnóstico", "El cliente paga 50 USD, participa en una entrevista y entrega información de sus procesos; recibe el informe en 48 horas."],
     ["Propuesta", "Se presentan opciones ajustadas a su presupuesto, con fases, criterios de aceptación y cronograma. La dirección fija los precios."],
     ["Construcción", "El equipo de construcción desarrolla la solución; el área de seguridad la audita y el cliente recibe avisos de avance con fecha de compromiso."],
     ["Cada mes", "El cliente recibe un informe de resultados. Los arreglos de lo entregado se cubren; los cambios nuevos se cotizan aparte."]], ["18%", "82%"]) + "</section>")
    # 8 Gobierno
    P.append(f"""<section class="chapter"><p class="eyebrow">Capítulo 8</p><h2>Gobierno y aprobaciones</h2>
<p class="lead">Todo el trabajo de los agentes se clasifica en tres niveles de aprobación (D-0057).</p>
{fig(g.d4(), "Figura 4. Flujo de aprobación del trabajo.", True)}
""" + tabla(["Nivel", "Quién aprueba", "Ejemplos"], [
     ["Nivel 1 · Delicado", "Siempre la dirección, al momento, por Telegram.", "Pagos, cobros, precios y cotizaciones; todo lo que se publica o se envía a nombre de la empresa; aceptar clientes, contratos y trámites; desplegar a producción; dar o quitar accesos; cambiar reglas."],
     ["Nivel 2 · Normal", "El jefe del área. Mientras no haya personal contratado, llega a la dirección en el lote diario de las 6:30 a. m.", "Un cambio de código verificado sin desplegar; un borrador de diagnóstico; la clasificación de un gasto ya pagado."],
     ["Nivel 3 · Autónomo", "El propio agente.", "Leer, investigar, preparar borradores, ordenar información y llevar registros internos."]], ["20%", "30%", "50%"]) + """
<div class="box"><p><b>Prohibido aunque alguien lo apruebe:</b> escribir claves en un repositorio, desactivar una prueba para que pase, que un agente utilice dinero real en Pixel Fund y que un agente apruebe en nombre de la dirección.</p></div>
<p>Cada aprobación queda sellada: si el contenido cambia después, la aprobación deja de ser válida. Todas las aprobaciones se registran con fecha y hora.</p></section>""")
    # 9 Conocimiento
    P.append("""<section class="chapter"><p class="eyebrow">Capítulo 9</p><h2>Base de conocimiento y habilidades</h2>
<h3>El cerebro de la empresa</h3>
<p>El cerebro es un repositorio de documentos que reúne quiénes somos, qué vendemos, cómo decidimos y todo lo decidido, con un índice que permite consultarlo sin leerlo completo. Está conectado con los proyectos: cada uno informa su estado al subir cambios y lee el cerebro al iniciar una sesión de trabajo. Así, cualquier agente consulta la misma verdad.</p>
<h3>La biblioteca de habilidades</h3>
<p>Las habilidades (<i>skills</i>) son instrucciones especializadas que un agente carga solo cuando las necesita. ALOIO mantiene una biblioteca única, compartida por todos los agentes. Para conformarla se revisaron 680 habilidades de tres proyectos de código abierto con licencia MIT, y se asignaron a cada agente las que fortalecen sus funciones:</p>""" + tabla(["Fuente", "Habilidades revisadas", "Aporte principal"], [
     ["ECC", "314", "Desarrollo de software, calidad, seguridad y operación de agentes."],
     ["headcount", "172", "Funciones de empresa: finanzas, legal, operaciones, mercadeo y proyectos."],
     ["Hermes Agent", "194", "Productividad, investigación, comunicación y depuración."]], ["22%", "22%", "56%"]) + """
<p>A ellas se suman habilidades especializadas de auditoría de seguridad, ingeniería inversa y diseño de diagramas, además de habilidades propias para la normativa dominicana (DGII, facturación electrónica, ONAPI), que se escribirán a partir de investigación local.</p>
<div class="box"><p><b>Control de entrada.</b> Ninguna habilidad se incorpora a la biblioteca sin pasar antes por SkillSpector, un escáner de seguridad que asigna un puntaje de riesgo. Los casos de riesgo alto los revisa el jefe de Seguridad antes de llegar a la dirección.</p></div></section>""")
    # 10 Estado
    P.append("""<section class="chapter"><p class="eyebrow">Capítulo 10</p><h2>Estado actual y hoja de ruta</h2>
<h3>Situación a la fecha</h3>
<ul>
<li>Etapa cero de la central prácticamente completa: estructura, fichas de los 41 agentes, especialidades del agente central, reglas de aprobación, guion de Recepción y oferta comercial aprobados.</li>
<li>ADJUDICADO en construcción, con partes en producción desde el 5 de octubre de 2026 y una auditoría de seguridad en curso.</li>
<li>J-ROD, aplicación de estadísticas de baloncesto en vivo, entregada y en uso.</li>
<li>Reels Studio, aplicación de edición automática de video para el primer cliente, en planificación de su código.</li>
<li>Pixel Fund en fase de práctica con agentes.</li>
<li>Empresa aún no registrada; la constitución de la SRL está planificada.</li></ul>
<h3>Orden de construcción de la central</h3>""" + tabla(["Orden", "Pieza", "Para qué"], [
     ["0", "Biblioteca de habilidades con su control de entrada", "Que todos los agentes compartan el mismo saber y nada inseguro entre."],
     ["1", "Agente central, versión 1", "Conocer el estado de toda la empresa sin abrir nada: resúmenes, preguntas y avisos por Telegram."],
     ["2", "Agente central, versión 2", "Aprobaciones por Telegram, encargos y avisos de servidores, pagos y renovaciones."],
     ["2b", "Seguridad en operación", "Vigilancia continua de la central encendida."],
     ["3", "Recepción por texto", "Filtrar prospectos en el chat del sitio y en WhatsApp."],
     ["4", "Comenta y recibe de Instagram", "Atraer prospectos y formar comunidad."],
     ["5", "Agentes de área y jefes", "Que los 41 agentes trabajen y sus jefes revisen."],
     ["6", "Voz", "Llamadas y notas de voz con Recepción."],
     ["7", "Facturación electrónica de clientes", "Emitir e-CF a través del proveedor autorizado."],
     ["8", "Oficina en 3D y cerebro visual", "Ver la empresa trabajando en tiempo real."]], ["10%", "40%", "50%"]) + """
<h3>Prioridades comerciales inmediatas</h3>
<p>En paralelo a la construcción, la empresa se concentra en conseguir su primer cliente pagado antes del 25 de noviembre de 2026: terminar las plantillas del informe de diagnóstico y de la propuesta, ofrecer la facturación electrónica como primer paquete aprovechando el plazo del 15 de noviembre para las pequeñas empresas, establecer alianzas con contadores y activar la captación por Instagram.</p></section>""")
    # 11 Pendientes
    P.append("""<section class="chapter"><p class="eyebrow">Capítulo 11</p><h2>Temas para decidir entre los socios</h2>
<p class="lead">Las decisiones de la etapa cero se aprobaron «por ahora» y quedan sujetas a la revisión conjunta de los socios (D-0076). Además, están pendientes los siguientes temas:</p>""" + tabla(["Tema", "Situación"], [
     ["Aporte del segundo socio", "Definir si el aporte a la SRL es de capital o de trabajo."],
     ["Aprobaciones", "Definir si las aprobaciones de nivel 1 serán de un socio o de ambos."],
     ["Constitución de la SRL", "Incluir la actividad de desarrollo y venta de aplicaciones informáticas, requisito para ser proveedor autorizado de facturación electrónica en el futuro."],
     ["Contador y abogado", "Seleccionar profesionales de confianza y definir dónde se llevará la contabilidad."],
     ["Precios", "Fijar los precios de los paquetes y los montos de mantenimiento, después del registro."],
     ["Cobros", "Elegir la plataforma de enlace de pago (Link de Pagos de AZUL, PayPal o ambas)."],
     ["Identidad visual", "Definir colores, tipografía y logotipo de la marca."],
     ["Servicios nuevos", "Fijar precio y alcance de la auditoría de seguridad y del desmonte de herramientas."]], ["28%", "72%"]) + """
<p style="margin-top:18pt;color:#4f5d75;font-size:8.5pt">Fuente: cerebro de ALOIO STUDIOS (repositorio ByAloio), decisiones D-0001 a D-0106, al 30 de octubre de 2026.</p></section>""")
    P.append("</body></html>")
    return "".join(P)

if __name__ == "__main__":
    h = build()
    # tipografías locales en los diagramas
    h = h.replace("'Geist', system-ui, sans-serif", "'Inter', 'Liberation Sans', sans-serif").replace("'Geist Mono', ui-monospace, Menlo, monospace", "'Liberation Mono', monospace").replace("'Instrument Serif', 'Times New Roman', serif", "'Lora', serif")
    open("/home/claude/aloio-diagramas/documento.html", "w").write(h)
    print("ok", len(h))
