# -*- coding: utf-8 -*-
"""
Propuesta del chatbot de WhatsApp.

Sin precios: ni los nuestros ni los de terceros. Vale para todo lo que se
publica, HTML y PDF.

Definicion de los planes (dueno, 3/11/2026): Esencial = armado con el PDF del negocio,
botones, sin IA; Profesional = con IA que entiende, NO conversacional;
Completo = conversacional con IA, entrenado con el PDF.

En la matriz de planes se usa "Si" y la raya, no un tilde: el glifo del tilde
no esta en las instancias estaticas que genera pdf_marca y saldria el
cuadradito de caracter faltante.
"""

TITULO = 'Chatbot de WhatsApp con IA'
SUBTITULO = ('Turnos, atención y seguimiento automáticos para negocios que '
             'trabajan con agenda.')
PIE = 'Chatbot de WhatsApp con IA'

SI, NO = 'Sí', '—'

FUNCIONES = [
    ('Agenda de turnos con disponibilidad real', SI, SI, SI),
    ('Evento automático en Google Calendar', SI, SI, SI),
    ('Recordatorios 24 h y 2 h antes', SI, SI, SI),
    ('Cancelar y reprogramar desde el chat', SI, SI, SI),
    ('Menú de botones y listas interactivas', SI, SI, SI),
    ('Carga inicial y puesta en marcha', SI, SI, SI),
    ('Información armada a partir de tu PDF', SI, SI, SI),
    ('Entiende lo que escribe el cliente, con IA', NO, SI, SI),
    ('Recomienda servicios según lo que pide', NO, SI, SI),
    ('Conversación libre con IA, entrenada con tu PDF', NO, NO, SI),
    ('Recuerda el hilo de la conversación', NO, NO, SI),
    ('Ficha del cliente y saludo por su nombre', NO, SI, SI),
    ('Seguimiento posterior al servicio', NO, SI, SI),
    ('Reactivación de clientes inactivos', NO, SI, SI),
    ('Derivación automática a una persona', NO, SI, SI),
    ('Catálogo, carrito y toma de pedidos', NO, NO, SI),
    ('Control de stock', NO, NO, SI),
    ('Lista de espera por cancelaciones', NO, NO, SI),
    ('Planes de sesiones y paquetes', NO, NO, SI),
    ('Cobros con Mercado Pago', NO, NO, SI),
]


def construir(Documento, C):
    d = Documento('propuesta-chatbot-zyntra', TITULO, SUBTITULO, pie=PIE, lid=.16)
    d.portada(['Tres planes. El presupuesto se arma para tu caso.'])

    d.seccion('', 'Qué es')
    d.parrafo(
        'Un asistente que atiende el WhatsApp del negocio las 24 horas, todos los '
        'días. Responde consultas, agenda turnos con disponibilidad real, envía '
        'recordatorios y hace seguimiento, sin intervención humana.')
    d.parrafo(
        'Se arma a partir de un PDF con la información de tu negocio, y según el plan '
        'atiende con menús de botones, con IA que entiende lo que el cliente escribe o '
        'conversando con IA en lenguaje natural. En los planes con IA, además, sabe '
        'cuándo dejar de responder y avisar a una persona.')
    d.espacio(2)
    d.dato('24/7', 'Atiende siempre, también de madrugada.')
    d.dato('&lt; 5 s', 'Tiempo de respuesta a cada mensaje.')
    d.dato('0', 'Turnos perdidos por no contestar a tiempo.')

    d.seccion('', 'Para qué rubros',
              'Cualquier negocio que trabaje con agenda: peluquerías y barberías, '
              'consultorios médicos y odontológicos, centros de estética, kinesiología '
              'y nutrición, estudios de tatuajes, gimnasios y entrenadores, talleres '
              'mecánicos, veterinarias, estudios contables y jurídicos.')
    d.parrafo(
        'El sistema no está atado a un rubro: los servicios, precios, horarios y '
        'profesionales se cargan al configurarlo.')

    d.salto()

    # ------------------------------------------------------------------ 01
    d.seccion('01', 'Cómo funciona',
              'El sistema conecta cuatro piezas. El cliente sólo ve WhatsApp; todo lo '
              'demás ocurre por detrás, en menos de cinco segundos.')
    d.titulo3('El recorrido de un mensaje')
    d.tabla(
        ['Paso', 'Qué pasa'],
        [['1', '<b>El cliente escribe.</b> Manda un mensaje al WhatsApp del negocio, en '
               'sus propias palabras.'],
         ['2', '<b>El sistema entiende.</b> Interpreta qué necesita: un turno, un precio, '
               'un producto o una consulta.'],
         ['3', '<b>Busca la información real.</b> Consulta la agenda, el catálogo y el '
               'historial de ese cliente.'],
         ['4', '<b>Responde y ejecuta.</b> Contesta, agenda el turno y crea el evento en '
               'Google Calendar.'],
         ['5', '<b>Hace el seguimiento.</b> Manda recordatorios y mensajes posteriores, '
               'sin que nadie los dispare.']],
        anchos=[9, 91])
    d.titulo3('Las piezas que intervienen')
    d.tabla(
        ['Pieza', 'Qué hace'],
        [['WhatsApp Business API', 'El número dedicado del bot, provisto por Meta.'],
         ['Motor de automatización', 'Entiende, decide y responde.'],
         ['Base de datos', 'Clientes, turnos, pedidos e historial.'],
         ['Google Calendar', 'La agenda real, por persona o por recurso.'],
         ['Inteligencia artificial', 'Interpreta el pedido y recomienda.']],
        anchos=[30, 70])

    d.salto()

    # ------------------------------------------------------------------ 02
    d.seccion('02', 'Los tres planes',
              'Tres alcances posibles. Todos incluyen la puesta en marcha, la carga '
              'inicial de datos y las pruebas junto al equipo. Se paga una sola vez.')
    d.tabla(
        ['Plan', 'Para quién es'],
        [['<b>Esencial</b>',
          'Armado a partir de tu PDF, con botones y <b>sin IA</b>. Tomamos tus preguntas '
          'frecuentes, servicios, precios y horarios y los convertimos en menús: el '
          'cliente elige opciones y reserva. Rápido, prolijo y sin vueltas.'],
         ['<b>Profesional</b>',
          '<b>Con IA, no conversacional.</b> El cliente escribe con sus palabras y la IA '
          'entiende qué quiere y lo lleva al paso correcto, pero responde con los mensajes '
          'que definimos con vos. Lo llama por su nombre, le hace seguimiento y recupera a '
          'los que dejaron de venir.'],
         ['<b>Completo</b>',
          '<b>Conversacional con IA, entrenado con tu PDF.</b> Conversa en lenguaje '
          'natural y contesta con lo que dice tu PDF. Además vende productos y cobra por '
          'WhatsApp: catálogo, carrito, control de stock, lista de espera, paquetes de '
          'sesiones y cobros con Mercado Pago.']],
        anchos=[18, 82])
    d.importante(
        'Para la mayoría de los negocios recomendamos el <b>Profesional</b>: el cliente '
        'escribe como habla, sin menús, y las respuestas siguen siendo las que vos '
        'aprobaste. Si querés que converse como una persona, el <b>Completo</b>.',
        'LA RECOMENDACIÓN')
    d.titulo3('Se puede empezar por abajo y subir después')
    d.parrafo(
        'Los planes son acumulativos. Si arrancás con el Esencial y más adelante '
        'querés pasar al Profesional, se abona únicamente la diferencia. No se rehace '
        'nada ni se pierde lo configurado.')

    d.salto()

    d.seccion('', 'Qué incluye cada plan')
    d.tabla(
        ['Función', 'Esencial', 'Profesional', 'Completo'],
        [[f, a, b, c] for f, a, b, c in FUNCIONES],
        anchos=[58, 14, 14, 14])

    d.salto()

    # ------------------------------------------------------------------ 03
    d.seccion('03', 'Mantenimiento y soporte',
              'WhatsApp cambia políticas, las plataformas rotan credenciales y los '
              'negocios cambian precios y horarios. El mantenimiento cubre que todo '
              'eso no rompa el sistema.')
    d.tabla(
        ['Qué cubre', 'Modalidad'],
        [['Monitoreo, actualizaciones, ajustes de textos, cambios de precios y '
          'horarios, y resolución de incidentes con prioridad',
          'Mensual · opcional']],
        anchos=[72, 28])
    d.titulo3('Si no se contrata el mantenimiento mensual')
    d.parrafo(
        'Cada intervención se cotiza por separado, según la índole del problema: no es lo mismo un ajuste de texto que una caída del servicio o '
        'un cambio de políticas de WhatsApp que obligue a rehacer una integración. El '
        'mantenimiento mensual cubre todo eso, con prioridad de atención.')

    # ------------------------------------------------------------------ 04
    d.seccion('04', 'Requisitos para funcionar',
              'Son condiciones de las plataformas, no decisiones nuestras. Conviene '
              'resolverlas antes de empezar la implementación.')
    d.titulo3('La línea de WhatsApp debe ser exclusiva del chatbot')
    d.parrafo(
        'El número que se conecte al sistema queda dedicado únicamente al chatbot. Al '
        'registrarlo en la API de WhatsApp, ese número deja de poder usarse con la '
        'aplicación normal: no se pueden leer ni enviar mensajes desde el celular.')
    d.parrafo(
        'Por eso no puede ser el número personal ni el que el negocio usa hoy para '
        'hablar con los clientes. Hay que dar de alta una línea nueva, destinada sólo '
        'a esto.')
    d.vinetas([
        'Línea telefónica nueva, que nunca haya tenido WhatsApp instalado.',
        'Cuenta de Meta Business con verificación de empresa: CUIT y constancia de '
        'inscripción.',
        'Cuenta de Google para el calendario donde se agendan los turnos.',
        'Tarjeta de crédito internacional para contratar las plataformas.'])
    d.importante(
        'Meta demora entre 1 y 15 días hábiles en verificar una empresa. Sin ese '
        'trámite el número queda limitado y no puede escribirle a cualquier cliente. '
        'Es el paso que conviene iniciar primero, porque no depende de nosotros.',
        'LA VERIFICACIÓN LLEVA TIEMPO')

    d.salto()

    # ------------------------------------------------------------------ 05
    d.seccion('05', 'Servicios que necesita para funcionar',
              'El sistema se apoya en servicios de terceros. Los contrata y abona '
              'directamente el negocio, a nombre propio. Hay dos formas de resolverlo.')
    d.titulo3('Opción A · Servidor propio')
    d.parrafo(
        'El motor de automatización corre en un servidor privado (VPS) a nombre del '
        'negocio, sin límites de uso.')
    d.tabla(
        ['Servicio', 'Detalle'],
        [['Servidor VPS', '8 GB RAM · uso ilimitado'],
         ['WhatsApp Business API', 'Meta · según volumen de mensajes'],
         ['Inteligencia artificial', 'Claude API · procesamiento de mensajes'],
         ['Base de datos', 'Clientes, turnos, pedidos e historial'],
         ['Meta Business', 'Cuenta de empresa'],
         ['Dominio', 'Subdominio propio del negocio']],
        anchos=[35, 65])

    d.titulo3('Opción B · Plataforma en la nube')
    d.parrafo(
        'Sin servidor propio: el motor corre en la nube y se contrata como un servicio '
        'mensual más. No requiere mantener un servidor, pero se paga por volumen de uso.')
    d.tabla(
        ['Servicio', 'Detalle'],
        [['Plataforma en la nube', 'Plan según volumen de operaciones'],
         ['WhatsApp Business API', 'Meta · según volumen de mensajes'],
         ['Inteligencia artificial', 'Claude API · procesamiento de mensajes'],
         ['Base de datos', 'Clientes, turnos, pedidos e historial'],
         ['Meta Business', 'Cuenta de empresa']],
        anchos=[35, 65])
    d.importante(
        'Recomendamos la <b>Opción A</b>: tiene exactamente las mismas funciones y no '
        'tiene techo de uso. La Opción B tiene sentido sólo si el negocio prefiere no '
        'tener ningún servidor a su nombre.',
        'LA RECOMENDACIÓN')

    d.salto()

    # ------------------------------------------------------------------ 06
    d.seccion('06', 'Cómo clasifica Meta los mensajes',
              'Meta separa los mensajes en categorías y cada una tiene sus reglas. La '
              'categoría no la elige el negocio: la asigna Meta al revisar cada '
              'plantilla.')
    d.tabla(
        ['Categoría', 'Cuándo se usa'],
        [['<b>Servicio</b>', 'Todo lo que el chatbot responde dentro de las 24 h desde '
          'que el cliente escribió'],
         ['<b>Utilidad</b>', 'Confirmaciones, recordatorios y avisos sobre algo que el '
          'cliente ya hizo'],
         ['<b>Marketing</b>', 'Promociones, reactivación de clientes inactivos y '
          'pedidos de reseña']],
        anchos=[22, 78])
    d.importante(
        'La ventana de 24 horas es la que ordena todo. Mientras la conversación la inicie '
        'el cliente, el chatbot puede contestarle con libertad durante las 24 horas '
        'siguientes. Cuando el negocio escribe primero (un recordatorio de turno, una '
        'promoción, un aviso de pedido listo) hace falta una plantilla aprobada.')

    d.seccion('', 'Cosas que conviene saber de antemano')
    d.vinetas([
        '<b>La clasificación la decide Meta y puede cambiarla después.</b> Una plantilla '
        'enviada como utilidad puede quedar como marketing sin que el negocio haya '
        'modificado nada. Ya nos pasó durante el desarrollo: dos plantillas de '
        'seguimiento post-tratamiento fueron reclasificadas.',
        '<b>Los mensajes de marketing exigen consentimiento.</b> Sólo se le pueden enviar '
        'a quien lo aceptó de forma explícita. El sistema ya lo controla: si no hay '
        'consentimiento, el envío se cancela solo en vez de mandarse. El cliente puede '
        'darse de baja respondiendo BAJA.',
        '<b>Si el cliente no responde, la ventana se cierra.</b> Pasadas las 24 horas '
        'desde su último mensaje, para volver a escribirle hace falta una plantilla. Por '
        'eso el chatbot está pensado para resolver la consulta mientras la conversación '
        'está viva.',
        '<b>Las tarifas las fija Meta y las cambia cada tanto.</b> Dependen de la '
        'categoría del mensaje y del país del cliente. Las vigentes las vemos juntos '
        'antes de contratar.'])

    d.seccion('', 'Cada mensaje automático necesita aprobación')
    d.parrafo(
        'Todo mensaje que el negocio envíe por iniciativa propia —recordatorios, '
        'confirmaciones, promociones— tiene que estar aprobado por Meta antes de poder '
        'usarse. Se envía el texto a revisión una sola vez y queda habilitado para '
        'siempre.')
    d.parrafo(
        'Los tiempos habituales son de 30 minutos a 2 horas para los mensajes de '
        'utilidad y de 2 a 6 horas para los de marketing. Si la revisión automática no '
        'alcanza, pasa a revisión humana y puede demorar hasta 48 horas. El chatbot '
        'atiende consultas desde el primer día, pero los mensajes automáticos se '
        'habilitan cuando Meta termina de revisar.')
    d.parrafo(
        'Un rechazo no es un problema: se corrige y se reenvía sin penalidad. '
        'El motivo más común es haber elegido la categoría equivocada.', 'chico')

    d.salto()

    # ------------------------------------------------------------------ 07
    d.seccion('07', 'Sobre la inteligencia artificial',
              'En los planes Profesional y Completo, la IA se puede desactivar. Conviene '
              'saber qué se pierde antes de decidirlo.')
    d.tabla(
        ['Con inteligencia artificial', 'Sin inteligencia artificial'],
        [['Entiende lo que el cliente escribe en sus propias palabras',
          'Sólo funciona con menús de botones'],
         ['Recomienda servicios según el problema que le cuenta', 'No puede recomendar nada'],
         ['Responde consultas de precios y de cómo trabaja el negocio',
          'Deriva a una persona todo lo que no sea un botón'],
         ['Recuerda lo que venían hablando (plan Completo)', 'Cada mensaje arranca de cero'],
         ['Detecta casos delicados y deriva sola',
          'El cliente tiene que pedir hablar con alguien']],
        anchos=[50, 50])
    d.parrafo(
        'Sin IA el chatbot sigue agendando, cancelando y tomando pedidos correctamente. '
        'Lo que pierde es la conversación: deja de parecer una persona y pasa a ser un '
        'menú telefónico. Recomendamos mantenerla.')

    # ------------------------------------------------------------------ 08
    d.seccion('08', 'Funciones que se cotizan aparte',
              'No están incluidas en ningún plan. Se pueden sumar cuando el negocio las '
              'necesite.')
    d.tabla(
        ['Función', 'En qué consiste'],
        [['Chatbot en Instagram', 'El mismo asistente respondiendo los mensajes directos '
                                  'de Instagram, con la misma agenda.'],
         ['Varias sucursales', 'Manejo de más de un local, con agendas, profesionales y '
                               'catálogos independientes.'],
         ['Panel web para el equipo', 'Pantalla propia para ver y gestionar turnos, '
                                      'clientes y pedidos sin usar Google Calendar.'],
         ['Integración con sistemas propios', 'Conexión con el sistema de gestión, '
                                              'facturación o CRM que el negocio ya use.']],
        anchos=[30, 70])

    d.parrafo(
        'Los servicios de terceros se contratan y abonan directamente por el negocio, a '
        'nombre propio. Zyntra no interviene en esos pagos ni los intermedia. En el plan '
        'Completo, Mercado Pago cobra además su comisión sobre cada operación.', 'chico')

    d.cierre(
        '¿Avanzamos?',
        'Quedamos a disposición para resolver cualquier duda y coordinar la puesta en '
        'marcha. Si querés, arrancamos por una llamada de veinte minutos para ver qué '
        'plan te conviene según lo que te preguntan todos los días.')
    return d.guardar()
