# What each trade's demo adds on top of demos_data.py: own layout, photos, copy and opening hours.
# All businesses, prices and listings are examples. Photos: Unsplash ids, checked by eye.

# open: weekday (0 = Sunday) -> list of (from, to) in hours. Drives "Abierto ahora" and the free booking slots.
def days(pattern):
    return {d: spans for ds, spans in pattern for d in ds}

EXTRA = {
'barberia': dict(
  icon='scissors', hero='split', svc='board', cta='Reservar cita',
  open=days([((1, 2, 3, 4, 5), [(10, 20.5)]), ((6,), [(10, 15)])]), slot=30,
  hero_pic='1596728325488-58c87691e9af', wide='1585747860715-2ba37e788b70', about_pics=('1512690459411-b9245aed614b', '1622286342621-4bd786c2447c'),
  gallery=['1585747860715-2ba37e788b70', '1605497788044-5a32c7078486', '1517832606299-7ae9b720a186', '1621605815971-fbc98d665033', '1536520002442-39764a41e987', '1532710093739-9470acff878f', '1599351431202-1e0f0137899a', '1521490683712-35a1cb235d1c', '1593702288056-7927b442d0fa'],
  gallery_alt=['El local', 'Repaso con máquina', 'Arreglo de barba a tijera', 'Herramientas', 'Los sillones', 'Afeitado a navaja', 'Contorno a navaja', 'Corte infantil', 'Corte a tijera'],
  pics=['1622286342621-4bd786c2447c', '1605497788044-5a32c7078486', '1517832606299-7ae9b720a186', '1532710093739-9470acff878f', '1521490683712-35a1cb235d1c', '1599351431202-1e0f0137899a'],
  mins=[30, 45, 20, 30, 25, 10],
  facts=[('map-pin', 'Calle de Ejemplo 12'), ('credit-card', 'Tarjeta y efectivo'), ('calendar-check', 'Con cita, sin esperar')],
  about_title='Oficio de barrio, sin prisas', why_title='Lo que notas desde la primera vez',
  why=[('clock', 'Tu hora es tu hora', 'Con cita previa entras cuando te toca. Sin cola ni revistas viejas.'), ('scissors', 'Primero preguntamos', 'Cómo lo llevas, cómo te peinas en casa y cuánto quieres que dure.'), ('droplets', 'Toalla caliente incluida', 'En cada barba y cada afeitado, con aceite al terminar.'), ('credit-card', 'El precio que ves', 'Está en la web y es el mismo que pagas en el local.')],
  gallery_title='Así se trabaja aquí', end=('¿Te guardamos el sillón?', 'Elige día y hora. Te confirmamos por WhatsApp.'),
  book_title='Reserva tu corte', calc_title='Calcula tu visita', calc_sub='Marca lo que te quieres hacer y verás el total y el tiempo.'),

'salon-belleza': dict(
  icon='sparkles', hero='arch', svc='tall', cta='Reservar cita',
  open=days([((1, 2, 3, 4, 5), [(10, 20)]), ((6,), [(10, 16)])]), slot=30,
  hero_pic='1519699047748-de8e457a634e', hero_pic2='1607779097040-26e80aa78e66', wide='1521590832167-7bcbfaa6381f', about_pics=('1633681926022-84c23e8cb2d6', '1595476108010-b4d1f102b1b1'),
  gallery=['1521590832167-7bcbfaa6381f', '1562322140-8baeececf3df', '1522337660859-02fbefca4702', '1519699047748-de8e457a634e', '1512290923902-8a9f81dc236c', '1540555700478-4be289fbecef', '1633681926022-84c23e8cb2d6', '1596462502278-27bfdc403348', '1595476108010-b4d1f102b1b1'],
  gallery_alt=['El salón', 'Peinado con secador', 'Manicura', 'Rizo natural', 'Tratamiento facial', 'Cabina de bienestar', 'Zona de peluquería', 'Maquillaje', 'Lavado con masaje'],
  pics=['1562322140-8baeececf3df', '1522337360788-8b13dee7a37e', '1607779097040-26e80aa78e66', '1570172619644-dfd03ed5d881', '1487412947147-5cebf100ffc2', '1544161515-4ab6ce6db874'],
  mins=[60, 120, 75, 60, 60, 50],
  facts=[('map-pin', 'Calle de Alcalá 52'), ('calendar-check', 'Cita a cualquier hora del día'), ('heart', 'Te asesoramos antes de empezar')],
  about_title='Primero te escuchamos. Luego, el espejo', why_title='Por qué sales con ganas de volver',
  why=[('sparkles', 'Un resultado que puedas mantener', 'Hablamos de tu rutina antes de elegir corte o color.'), ('leaf', 'Producto según tu piel y tu pelo', 'Cuéntanos tus alergias y lo adaptamos.'), ('banknote', 'Presupuesto antes de empezar', 'En color y mechas te decimos el total, sin sorpresas.'), ('calendar-days', 'También los sábados', 'De 10:00 a 16:00, para quien trabaja entre semana.')],
  gallery_title='Un rato para ti', end=('Regálate una hora', 'Elige tratamiento, día y hora. Te confirmamos por WhatsApp.'),
  book_title='Pide tu cita', calc_title='Prepara tu sesión', calc_sub='Combina tratamientos y mira el total y el tiempo antes de venir.'),

'clinica-dental': dict(
  icon='smile', hero='soft', svc='rows', cta='Pedir primera visita',
  open=days([((1, 2, 3, 4, 5), [(9, 20)]), ((6,), [(9, 14)])]), slot=30,
  hero_pic='1629909615184-74f495363b67', wide='1445527815219-ecbfec67492e', about_pics=('1667133295315-820bb6481730', '1588776814546-1ffcf47267a5'),
  gallery=['1445527815219-ecbfec67492e', '1629909615184-74f495363b67', '1667133295315-820bb6481730', '1616391182219-e080b4d1043a', '1606811971618-4486d14f3f99', '1593022356769-11f762e25ed9', '1629909613654-28e377c37b09', '1606811841689-23dfddce3e95', '1609840114035-3c981b782dfe'],
  gallery_alt=['La clínica', 'Gabinete', 'Revisión con cámara', 'Gabinete con vistas', 'Limpieza', 'Modelo de implante', 'Sala de tratamiento', 'Radiografía', 'Alineador'],
  pics=['1593022356769-11f762e25ed9', '1606811971618-4486d14f3f99', '1609840114035-3c981b782dfe', '1588776814546-1ffcf47267a5', '1598256989800-fe5f95da9787', '1667133295315-820bb6481730'],
  mins=[45, 45, 30, 40, 60, 40],
  facts=[('map-pin', 'Calle de Serrano 45'), ('calendar-check', 'Sábados por la mañana'), ('shield-check', 'Presupuesto por escrito')],
  about_title='Te explicamos cada paso antes de darlo', why_title='Pensada para quien lleva años evitando ir',
  why=[('scan-search', 'Lo ves antes de decidir', 'Te enseñamos las imágenes de tu boca y qué significa cada una.'), ('smile', 'A tu ritmo', 'Si vienes con nervios, dilo al reservar y tendrás una cita más larga.'), ('banknote', 'Cuotas claras', 'Presupuesto cerrado por escrito y pago en plazos si lo necesitas.'), ('calendar-days', 'Sin pedir el día libre', 'Abrimos hasta las 20:00 y los sábados por la mañana.')],
  gallery_title='Conoce la clínica antes de venir', end=('Empieza por una revisión', 'Elige día y hora. Te confirmamos por WhatsApp.'),
  book_title='Pide tu primera visita', calc_title='Hazte una idea del coste', calc_sub='Marca lo que te interesa. El presupuesto final se cierra en consulta.',
  visit=['Revisión completa', 'Imágenes de tu boca', 'Plan y precio por escrito']),

'gimnasio': dict(
  icon='dumbbell', hero='full', svc='tiles', cta='Probar gratis',
  open=days([((1, 2, 3, 4, 5), [(7, 22)]), ((6,), [(9, 14)])]), slot=60,
  hero_pic='1517963879433-6ad2b056d712', wide='1534438327276-14e5300c3a48', about_pics=('1581009146145-b5ef050c2e1e', '1571388208497-71bedc66e932'),
  gallery=['1534438327276-14e5300c3a48', '1549060279-7e168fcee0c2', '1518310383802-640c2de311b2', '1599058917212-d750089bc07e', '1571388208497-71bedc66e932', '1526506118085-60ce8714f8c5', '1593079831268-3381b0db4a77', '1581009146145-b5ef050c2e1e', '1540497077202-7c8a3999166f'],
  gallery_alt=['Zona de mancuernas', 'Peso muerto', 'Clase en grupo', 'Cuerdas', 'Máquinas de fuerza', 'Dominadas', 'Sala de cardio', 'Entreno con mancuernas', 'Sala principal'],
  pics=['1571019613454-1cb2f99b2d8b', '1517836357463-d25dfeac3438', '1581009146145-b5ef050c2e1e', '1599058917212-d750089bc07e', '1518310383802-640c2de311b2', '1490645935967-10de6ba17061'],
  mins=[50, 50, 30, 45, 45, 40],
  facts=[('map-pin', 'Calle de Ejemplo 41'), ('calendar-check', 'Primera evaluación gratis'), ('shield-check', 'Sin permanencia')],
  about_title='Nadie entrena solo el primer mes', why_title='Lo que te hace volver el martes',
  why=[('dumbbell', 'Te corrigen la técnica', 'Hay alguien en sala para mirarte, no solo para abrir la puerta.'), ('trending-up', 'Ves tu progreso', 'Medimos fuerza y constancia contigo cada mes.'), ('clock', 'De 07:00 a 22:00', 'Antes del trabajo, a mediodía o cuando acabas.'), ('users', 'Grupos pequeños', 'Te llamarán por tu nombre desde la primera semana.')],
  gallery_title='Aquí se viene a entrenar', end=('Ven a probarlo', 'Una evaluación gratis, sin compromiso. Elige el día.'),
  book_title='Reserva tu prueba', calc_title='Suma tus extras', calc_sub='Marca lo que quieres añadir a tu cuota.'),

'restaurante': dict(
  icon='flame', hero='center', svc='carta', cta='Reservar mesa',
  open=days([((2, 3, 4, 5, 6, 0), [(13, 16), (20, 23)])]), slot=30,
  hours=[('Martes a domingo', '13:00 – 16:00 y 20:00 – 23:00'), ('Lunes', 'Cerrado')],
  hero_pic='1414235077428-338989a2e8c0', wide='1590846406792-0adc7f938f1d', about_pics=('1551218808-94e220e084d2', '1510812431401-41d2bd2722f3'),
  gallery=['1590846406792-0adc7f938f1d', '1600891964092-4316c288032e', '1510812431401-41d2bd2722f3', '1555939594-58d7cb561ad1', '1517248135467-4c7edcad34c4', '1504674900247-0877df9cc836', '1551218808-94e220e084d2', '1540189549336-e6e99c3679fe', '1550966871-3ed3cdb5ed0c'],
  gallery_alt=['La sala de noche', 'Carne a la brasa', 'Brindis', 'Costillas y pan', 'Comedor', 'Platos para compartir', 'En la cocina', 'Ensalada de temporada', 'Comedor de día'],
  pics=['1540189549336-e6e99c3679fe', '1625944227313-4f7f68e6b3fa', '1600891964092-4316c288032e', '1467003909585-2f8a72700288', '1551024506-0bccd828d307', '1488477181946-6428a0291777'],
  mins=[0] * 6,
  more=[('Entrantes', 'Croquetas de la casa', 'Seis unidades, de jamón o de setas.', 10), ('Entrantes', 'Pan de masa madre', 'Con mantequilla ahumada.', 4), ('Brasa', 'Costillas a fuego lento', 'Ocho horas de brasa suave.', 19), ('Brasa', 'Coliflor entera asada', 'Con tahini y limón. Plato vegetariano.', 15), ('Postres', 'Torrija a la brasa', 'Con helado de leche merengada.', 7), ('Postres', 'Quesos con membrillo', 'Tres quesos de pastor.', 9)],
  facts=[('map-pin', 'Plaza de Ejemplo 7'), ('users', 'Grupos de hasta 60 personas'), ('leaf', 'Alérgenos en sala y al reservar')],
  about_title='El fuego se enciende a las once', why_title='Para qué nos eligen',
  why=[('leaf', 'Comer de temporada', 'La carta cambia con el mercado, no con la moda.'), ('wine', 'Un vino para cada plato', 'Pregunta en sala y te recomendamos por copas.'), ('door-open', 'Un comedor aparte', 'Para comidas de empresa y celebraciones.'), ('party-popper', 'Menús cerrados', 'Sabes lo que cuesta por persona antes de reservar.')],
  gallery_title='Una noche en Brasa & Olivo', end=('¿Cuántos seréis?', 'Elige día y hora. Te confirmamos la mesa por WhatsApp.'),
  book_title='Reserva tu mesa', calc_title='Calcula tu menú de grupo', calc_sub='Elige menú y personas. Verás el total al momento.'),

'inmobiliaria': dict(
  icon='key-round', hero='frame', svc='homes', cta='Pedir visita',
  open=days([((1, 2, 3, 4, 5), [(9, 20)]), ((6,), [(10, 16)])]), slot=60,
  hero_pic='1600607687920-4e2a09cf159d', wide='1539037116277-4db20889f2d4', about_pics=('1600210492486-724fe5c67fb0', '1560520653-9e0e4c89eb11'),
  gallery=['1600607687920-4e2a09cf159d', '1564013799919-ab600027ffc6', '1556911220-bff31c812dba', '1600585154340-be6161a56a0c', '1552321554-5fefe8c9ef14', '1502672260266-1c1ef2d93688', '1600047509807-ba8f99d2cdde', '1560448204-e02f11c3d0e2', '1539037116277-4db20889f2d4'],
  gallery_alt=['Salón con patio', 'Villa con piscina', 'Cocina', 'Casa de noche', 'Baño', 'Estudio luminoso', 'Fachada', 'Salón con vistas', 'Madrid desde arriba'],
  pics=['1600607687939-ce8a6c25118c', '1564013799919-ab600027ffc6', '1600585154340-be6161a56a0c', '1560448204-e02f11c3d0e2', '1600210492486-724fe5c67fb0', '1502672260266-1c1ef2d93688'],
  mins=[0] * 6,
  homes=[(3, 2, 150, 'Chamberí'), (5, 3, 350, 'Aravaca'), (4, 3, 220, 'Pozuelo'), (3, 3, 200, 'Retiro'), (2, 2, 95, 'Salamanca'), (1, 1, 45, 'Centro')],
  facts=[('map-pin', 'Calle de Serrano 45'), ('users', 'Un solo asesor de principio a fin'), ('clock', 'Respuesta en 24 h')],
  about_title='Te decimos también lo que no encaja', why_title='Cómo te ayudamos',
  why=[('search', 'Ves menos casas, y mejores', 'Filtramos antes por ti, para no perder sábados enteros.'), ('ruler', 'Un precio realista', 'Valoramos con ventas de tu zona, no con anuncios.'), ('scale', 'Papeles revisados', 'Nota simple, cargas y comunidad antes de firmar.'), ('key-round', 'Hasta las llaves', 'Te acompañamos en la notaría y en la entrega.')],
  gallery_title='Casas que apetece visitar', end=('Cuéntanos qué buscas', 'Pide una visita o una valoración. Te respondemos por WhatsApp.'),
  book_title='Pide una visita', calc_title='Calcula tu cuota', calc_sub='Mueve los valores y mira una cuota mensual orientativa.'),
}

# The four plans. Single source for the demos: a price change goes here (and in the other places of the guide).
PLANS = {
'express': dict(name='Básica', price='450 €', size='1 página', time='5–7 días', support='15 días de soporte', rounds='1 ronda de cambios',
  gives=['Una página con lo esencial de tu negocio', 'Botones de WhatsApp y email', 'Adaptada al móvil y preparada para Google'], next=('pyme', 'Con Negocio añades una página para cada tema: servicios, galería, quiénes sois y contacto.')),
'pyme': dict(name='Negocio', price='950 €', size='hasta 5 páginas', time='10–14 días', support='30 días de soporte', rounds='2 rondas de cambios',
  gives=['Hasta 5 páginas, cada una con su tema', 'Google entiende qué ofreces, dónde estás y tu horario', 'Galería, mapa, horario y formulario a WhatsApp'], next=('pro', 'Con Pro añades la reserva en 4 pasos y la calculadora de precios.')),
'pro': dict(name='Pro', price='1.490 €', size='hasta 8 páginas', time='2–3 semanas', support='30 días de soporte', rounds='2 rondas de cambios',
  gives=['Reserva en 4 pasos que te llega por WhatsApp', 'Calculadora de precios', 'Hasta 8 páginas con galería'], next=('premium', 'Con Premium, tu cliente recorre tu local haciendo scroll.')),
'premium': dict(name='Premium', price='2.490 €'),
}
PREMIUM = ('barberia', 'salon-belleza', 'restaurante', 'gimnasio', 'inmobiliaria')

# One-page portfolio for a photographer (site only). Same look system, its own layout.
PHOTO = dict(brand='Lumen Studio', sector='Fotografía en Madrid', upper=False,
  font='Bricolage+Grotesque:opsz,wght@12..96,400;12..96,600;12..96,800&family=Instrument+Sans:wght@400;600;700', fh="'Bricolage Grotesque',sans-serif", fb="'Instrument Sans',sans-serif",
  theme=dict(bg='#f4f4f2', surface='#e8e8e4', card='#ffffff', text='#16181a', muted='#585d61', accent='#c2280f', on='#ffffff', line='#d3d3cd', radius='0px', btn='0px'),
  title='Fotos que dan ganas de conocerte', lead='Retrato, producto, bodas y espacios. Dime para qué son las fotos y preparo la sesión contigo.',
  address='Calle de Velázquez 45, Madrid', hours=[('Lunes a sábado', '10:00 – 20:00'), ('Domingo', 'Cerrado')], svc_page='Trabajos', svc_title='Trabajos',
  about=['', ''], perks=[],
  services=[('Retrato', 'Retrato profesional', 'Para LinkedIn, tu web o un book. Una hora de estudio y 10 fotos retocadas.', 180, 'Desde 180 €', ''), ('Producto', 'Producto y moda', 'Fondo liso o escena montada, listas para tu tienda online.', 350, 'Desde 350 €', ''), ('Eventos', 'Bodas y eventos', 'De la preparación al baile, o solo las horas que necesites.', 300, 'Desde 300 €', ''), ('Espacios', 'Locales e interiores', 'Tu negocio con buena luz, para la web y la ficha de Google.', 220, 'Desde 220 €', '')],
  faq=[('¿Cuándo recibo las fotos?', 'En este ejemplo, en 7 días, en una galería privada para descargar.'), ('¿Puedo elegir las que se retocan?', 'Sí. Ves todas las tomas y marcas tus favoritas.'), ('¿Hacéis sesiones fuera del estudio?', 'Sí, en todo Madrid. En tu casa, en tu local o en la calle.'), ('¿Y si no me gusta salir en fotos?', 'Le pasa a casi todo el mundo. Empezamos despacio y te voy guiando.')])
PHOTO_X = dict(icon='camera', hero='film', svc='board', cta='Reservar sesión', open=days([((1, 2, 3, 4, 5, 6), [(10, 20)])]), slot=60,
  pics=[''] * 4, mins=[60, 120, 180, 90], facts=[], wide='1554048612-b6a482bc67e5',
  strip=[('1534528741775-53994a69daeb', 'Retrato con luz azul'), ('1519741497674-611481863552', 'Ramo de novia al atardecer'), ('1505740420928-5e560c06d30e', 'Auriculares sobre amarillo'), ('1531746020798-e6953c6e8e04', 'Retrato sobre rosa'), ('1487958449943-2429e8be8625', 'Edificio blanco')],
  works=[('Retrato', '1534528741775-53994a69daeb', 'Retrato con luz azul', 1), ('Producto', '1505740420928-5e560c06d30e', 'Auriculares sobre amarillo', 0), ('Eventos', '1519741497674-611481863552', 'Ramo de novia', 1), ('Espacios', '1487958449943-2429e8be8625', 'Edificio blanco', 0), ('Retrato', '1492562080023-ab3db95bfbce', 'Retrato en el campo', 0),
         ('Producto', '1523275335684-37898b6baf30', 'Reloj sobre gris', 0), ('Retrato', '1531746020798-e6953c6e8e04', 'Retrato sobre rosa', 1), ('Eventos', '1606216794074-735e91aa2c92', 'Pareja entre palmeras', 1), ('Producto', '1512496015851-a90fb38ba796', 'Bodegón de maquillaje', 0), ('Espacios', '1600585154340-be6161a56a0c', 'Casa al anochecer', 0), ('Eventos', '1519225421980-715cb0215aed', 'Mesa de boda', 0), ('Retrato', '1506794778202-cad84cf45f1d', 'Retrato en negro', 1)],
  steps=[('Hablamos 10 minutos', 'Para qué son las fotos, dónde se van a ver y qué ropa llevar.'), ('Hacemos la sesión', 'Con pausas y viendo las tomas en pantalla sobre la marcha.'), ('Eliges tus favoritas', 'En una galería privada. Retoco esas y te las mando en alta.')],
  end=('¿Cuándo hacemos las fotos?', ''))
