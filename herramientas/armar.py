"""Arma index.html (español) y en/index.html (inglés) con la misma plantilla. Uso: python3 herramientas/armar.py

Para cambiar un texto, edítalo aquí en los dos idiomas y vuelve a correrlo. No edites los HTML a mano.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import camino

RAIZ = Path(__file__).resolve().parent.parent
WEB = 'https://jos5dev.com/'
QA = 'https://github.com/JFabrizzio5/Preguntas-Jos5dev/blob/main/'
LI = 'https://www.linkedin.com/in/joseph-fabrizzio-hernandez-gonzalez-045b91270/'
REDES = {'TikTok': 'https://www.tiktok.com/@jos5dev', 'Instagram': 'https://www.instagram.com/jos5dev/', 'YouTube': 'https://www.youtube.com/@Jos5Dev',
         'Facebook': 'https://www.facebook.com/profile.php?id=61596376684305', 'LinkedIn': LI, 'GitHub': 'https://github.com/JFabrizzio5'}

ES = dict(
    lang='es', raiz='/', otra='/en/', otra_n='English', otra_l='en',
    titulo='Joseph Fabrizzio Hernández (Jos5dev) · Programador mexicano y líder técnico',
    desc='Programador mexicano, líder técnico y cofundador de CometaX, consultora de software en Ciudad de México. Mi historia, mis proyectos y cómo trabajo.',
    saltar='Ir al contenido', n1='Mi camino', n2='CometaX', n3='Entrevista', cta='Escríbeme',
    w1='<i>Líder</i> <i>técnico</i>', w2='Jos5dev', w3='Arquitecto', w4='Fundador',
    cargo='Programador mexicano. Empecé a los 10 por Minecraft, me titulé a los 19 y hoy dirijo equipos y mi propia consultora.', cta2='Lee mi entrevista',
    f1='Un sistema se conoce el día que falla.', f2='Yo diseño para ese día.',
    cam_t='Mi camino', cam=[
        ('10 años', 'Quería saber cómo estaba hecho Minecraft', 'Lo busqué, encontré que era Java y me puse a aprender. Casi todo estaba en inglés y yo no sabía ni buscar los errores.', ''),
        ('2017', 'Le di cuerpo al código', 'En la secundaria técnica aprendí electrónica y Arduino. Con mi equipo de minisumo quedamos en tercer y cuarto lugar nacional.', 'EST 43'),
        ('2020', 'La pandemia me dio clientes', 'Empecé cobrando a los 14, dando clases y reparando computadoras. Después hice páginas y sistemas de pedidos. Nadie preguntaba mi edad. Hubo páginas completas por 200 pesos.', 'Freelance'),
        ('2022', 'Las primeras empresas y un robot', 'Entré a Kanoha TI y a Donkeyfood, un sistema para cafeterías. Y programé en DonkPink, un equipo de FIRST Tech Challenge que ganó un premio regional y otro nacional.', 'Kanoha TI, Donkeyfood, DonkPink'),
        ('2023', 'Mi primer equipo', 'En Oblivion Corp dirigí a cinco personas. Hicimos juegos de terapia para niños con discapacidad, con un diario para que su familia viera los avances.', 'Oblivion Corp'),
        ('2024', 'Un sistema tras otro', 'Certificados con QR para Escuela Valle, un mercado para la comunidad del Poli y las ventas de Avapa Joyerías. Y en un solo día, MODSaes: una extensión para armar horarios que pasó de 2,000 descargas.', 'Escuela Valle, Polimarket, Avapa, MODSaes-Open'),
        ('Director', 'De programador a dirigir los proyectos', 'Entré a JMB Contadores en 2023. Al año siguiente ya dirigía sus proyectos de TI: una plataforma fiscal con 157 bases, una por empresa, y unas 5,700 descargas del SAT al mes.', 'JMB Contadores'),
        ('19 años', 'Aposté el semestre y me titulé', 'Dejé la universidad para presentar el examen del Ceneval. Todos parecían tener más de 40. Pasé, defendí mi proyecto y salí licenciado en Informática por experiencia.', 'Acuerdo 286'),
        ('2025', 'Los sistemas que nadie quería tocar', 'Con Punto Zip llevé a la nube el sistema de CROC Seguros, del que solo quedaba el compilado. También hice la plataforma de precios de TRATON / International y el aula en línea de un programa académico de Merck.', 'Punto Zip, CROC Seguros, TRATON / International, Merck'),
        ('2026', 'Una red de gasolineras', 'Armé un equipo de cuatro para PermerGas, con más de 16 estaciones, y pasamos 26 funciones de AWS a una sola API. También dirigí la modernización del sitio del hotel The Alest.', 'PermerGas, The Alest'),
        ('Hoy', 'Construyo lo mío', 'Cofundé CometaX, donde hacemos sistemas para empresas y nuestros propios productos. Y lo cuento en videos, por si a alguien de 10 años le sirve.', 'CometaX, Rankit, Eventotes, JFastFramework')],
    p_t='Todos los proyectos', p_p='Empresas, clientes y productos, del más reciente al primero.', p=[
        ('CometaX', 'Desde 2025', 'Consultora de software que cofundé: sistemas a la medida, IA aplicada y mantenimiento.', 'https://cometax.click'),
        ('Rankit', 'CometaX', 'Torneos de esports: repeticiones, marcador en vivo y conexión con OBS. Laravel, .NET y Python.', 'https://rankit.pro'),
        ('Eventotes', 'CometaX', 'Salones de eventos: reservas, contratos con firma digital, pagos y una página por cliente.', 'https://eventotes.com'),
        ('JFastFramework', '2026', 'Mi framework de microservicios sobre FastAPI, abierto y publicado en PyPI.', 'https://github.com/JFabrizzio5/JFastFramework'),
        ('PermerGas', '2025 a 2026', 'Red de más de 16 gasolineras: Spring Boot, Angular, NestJS y monitoreo con Grafana.', ''),
        ('The Alest', '2026', 'Modernización del sitio del hotel, con cuatro desarrolladores y marketing.', ''),
        ('JMB Contadores', '2023 a 2026', 'Plataforma contable y fiscal: Laravel, FastAPI, Vue y MongoDB. Entré como programador y terminé de director de proyectos de TI.', ''),
        ('TRATON / International', 'Con Punto Zip', 'Precios e inventario de camiones seminuevos para 19 distribuidores. .NET 10, Angular y más de 300 pruebas.', ''),
        ('CROC Seguros', 'Con Punto Zip', 'Rescate de un sistema en Visual Basic .NET sin código fuente, de un servidor local a AWS.', ''),
        ('Máster en Endoginecología', 'Con Punto Zip', 'Aula en línea de un programa académico de Merck: videos, evaluaciones y constancias. Laravel y Livewire.', ''),
        ('Docs en Línea', 'Con Punto Zip', 'Pagos de suscripciones, inscripciones y las votaciones de un festival de cine.', ''),
        ('MODSaes-Open', '2024', 'Extensión de Chrome para armar horarios en el IPN. Hecha en un día, con más de 2,000 descargas.', 'https://github.com/JFabrizzio5/MODSaes-Open'),
        ('Avapa Joyerías', '2024', 'Sistema de ventas y panel administrativo.', ''),
        ('Escuela Valle', '2023 a 2024', 'Escuela de inglés: inscripciones, calificaciones y certificados que se validan con QR. Django, Vue y Kotlin.', ''),
        ('Polimarket', '2023 a 2024', 'Mercado digital para la comunidad del Politécnico, con mensajes y correos.', ''),
        ('Oblivion Corp', '2023', 'Juegos web de terapia para niños con discapacidad y un diario para sus familias.', ''),
        ('DonkPink', '2022 a 2023', 'Programación del robot en FIRST Tech Challenge. Connect Award regional y Control Award nacional.', ''),
        ('Donkeyfood', '2022 a 2023', 'Sistema web y móvil para una cadena de cafeterías, en Java.', ''),
        ('Kanoha TI', '2022', 'Contenido digital con criptomonedas, en Kotlin y con MetaMask.', '')],
    cx_t='CometaX, la consultora de software que cofundé', cx_p='Somos una consultora de software en Ciudad de México. Trabajamos con pequeñas y medianas empresas de todo el país: entendemos la operación, construimos el sistema y lo cuidamos cada mes.',
    cx=[('Software a la medida', 'Sistemas web, aplicaciones móviles y paneles hechos para tu operación.'), ('Rescate de sistemas', 'Tomamos lo que dejó otro proveedor, aunque falten documentos o código.'), ('Integraciones', 'Conectamos tu punto de venta, tu contabilidad, tus pagos y tus hojas de cálculo.'), ('Automatización', 'Lo que tu equipo copia y pega todos los días se hace solo.'), ('Inteligencia artificial', 'Búsqueda en tus documentos, voz a texto y clasificación, donde sí ahorra tiempo.'), ('Mantenimiento mensual', 'Alguien contesta cuando algo se rompe, con planes y precios publicados.')], cx_b='Conoce CometaX',
    d_t='Antes de contratar a alguien de software', d=[
        ('¿Cómo elijo una consultora de software en México?', 'Pide tres cosas: que entienda tu negocio antes de cotizar, que el código y los accesos queden a tu nombre y que te enseñe un avance funcionando cada dos semanas. Si alguna te la niegan, sigue buscando. CometaX ofrece un diagnóstico gratuito para empezar.'),
        ('¿Me conviene un programador independiente o una consultora?', 'Un programador independiente funciona bien para algo pequeño y definido. Una consultora conviene cuando el sistema sostiene tu operación y necesitas que alguien conteste aunque una persona se enferme. He trabajado de las dos formas.'),
        ('¿Qué distingue a un buen líder técnico?', 'Que te explica el riesgo en dinero y no en siglas, que deja a otros capaces de seguir sin él y que dice que no cuando hace falta. Pregúntale por un error suyo: la respuesta te dice más que su currículum.'),
        ('¿Puedes rescatar un sistema que hizo otra persona?', 'Sí, es de lo que más hago. Primero reviso qué hay, quién tiene los accesos y qué se puede perder. Después decidimos si conviene arreglar, migrar por partes o rehacer. He migrado un sistema del que solo quedaba el programa compilado.'),
        ('¿Trabajas con empresas fuera de Ciudad de México?', 'Sí. Vivo en Ciudad de México y he trabajado a distancia con empresas de otros lugares, en español.')],
    torre_alt='Un edificio que se construye piso por piso: análisis, sistemas a la medida, integraciones, automatización, inteligencia artificial aplicada y mantenimiento cada mes.',
    torre=[('Primero entendemos tu negocio', 'Análisis antes de escribir código.'), ('Construimos a la medida', 'Web, móvil y paneles, conectados con lo que ya usas.'), ('Y lo cuidamos cada mes', 'Automatización, IA donde sí ahorra tiempo y mantenimiento.')],
    p1='Torneos de esports de principio a fin: inscripciones, brackets, puntaje en vivo y marcadores para la transmisión.', p1b='Abrir rankit.pro',
    p2='El control completo de un salón de eventos: contratos, pagos y una página para cada cliente.', p2b='Abrir eventotes.com',
    cap='Captura de la página de', tec='Con esto construyo, rescato y mantengo',
    g=[('Construyo', 'Una plataforma fiscal con 157 bases, una por empresa, y 2.7 millones de documentos.'), ('Rescato', 'Migré a la nube el sistema de una aseguradora sin tener el código fuente.'), ('Mantengo', 'Con pruebas, respaldos, monitoreo y documentación que alguien más entiende.')],
    v_t='Lo explico en un minuto', v_p='Ingeniería, contratación y negocio para que lo entienda cualquiera. También los dueños de negocio.',
    v=[('El proyecto más difícil', 'Instagram'), ('Les secuestraron la información', 'Facebook'), ('Cada año saben menos', 'Instagram'), ('Capacita a tu equipo gratis', 'Facebook')], ver='Ver en', todos='Todos mis videos:',
    sis_alt='Una maqueta en 3D: los pedidos entran a una API, pasan por una cola y tres servidores los procesan. Uno se cae, la cola le pasa el trabajo a otro y no se pierde ningún pedido.',
    sis=[('Entran pedidos', 'Cada parte hace una sola cosa.'), ('Un servidor se cae', 'A media tarea.'), ('La cola se lo pasa a otro', 'Nota que nadie contestó.'), ('Cero pedidos perdidos', 'El cliente no se enteró.')],
    e1='¿Me quieres contratar?', e2='Primero conóceme.',
    e=[('¿Por qué debería contratarte?', 'entrevista/por-que-contratarte.md'), ('Cuéntame de un error tuyo', 'entrevista/un-error.md'), ('¿Qué pasa con mi empresa si te vas?', 'entrevista/si-te-vas.md'), ('¿Cuándo no debería contratarte?', 'entrevista/cuando-no-contratarme.md'), ('¿Cómo te titulaste a los 19?', 'titularme/a-los-19.md')],
    e_b='Lee la entrevista completa', e_u='https://jfabrizzio5.github.io/Preguntas-Jos5dev/', duda_alt='Joseph con la mano en la barbilla, pensando',
    l_t='Lo que cambió después',
    l=[('De 7 minutos a segundos', 'Importar facturas dejó de bloquear la pantalla. Mismo servidor, otro orden: primero confirma y lo pesado se procesa por lotes.', 'JMB Contadores, director de proyectos de TI, 2024 a 2026'),
       ('De un servidor viejo a la nube, sin código', 'Solo quedaba el programa compilado. Lo llevé a AWS estudiando cómo se comportaba.', 'CROC Seguros, arquitecto consultor con Punto Zip'),
       ('6,960 casos comparados', 'Cambié el motor de precios de una plataforma de camiones y comprobé caso por caso que contestara lo mismo.', 'TRATON / International, arquitecto consultor con Punto Zip')],
    c_alt='Carrusel en 3D con insignias oficiales de AWS Serverless y de Google Cloud', c_p='Todas se pueden comprobar en', c_y='y la lista completa está en',
    j_alt='Se escriben los comandos pip install jfastframework, jfast start shop y jfast dev, y el proyecto se arma en bloques con FastAPI, PostgreSQL, Redis y Vue.', copiar='Copiar comando', copiado='Copiado', j_b='Ver el código',
    k_t='¿Tu sistema ya no da para más?', k_p='Cuéntame qué se está rompiendo, desde cuándo y qué has intentado. No mandes contraseñas.', k_b2='Diagnóstico gratis en CometaX',
    pie='Joseph Fabrizzio Hernández González, Ciudad de México', viejo='La versión con Linux, macOS y Windows')
EN = dict(
    lang='en', raiz='/en/', otra='/', otra_n='Español', otra_l='es',
    titulo='Joseph Fabrizzio Hernández (Jos5dev) · Mexican software engineer and tech lead',
    desc='Mexican software engineer, tech lead and co-founder of CometaX, a software consultancy in Mexico City. My story, my projects and how I work.',
    saltar='Skip to content', n1='My path', n2='CometaX', n3='Interview', cta='Email me',
    w1='<i>Tech</i> <i>lead</i>', w2='Jos5dev', w3='Architect', w4='Founder',
    cargo='Mexican software engineer. I started at 10 because of Minecraft, earned my degree at 19, and now lead teams and my own consultancy.', cta2='Read my interview',
    f1='You only know a system the day it fails.', f2='I design for that day.',
    cam_t='My path', cam=[
        ('Age 10', 'I wanted to know how Minecraft was made', 'I looked it up, found out it was Java and started learning. Almost everything was in English and I did not even know how to search for an error.', ''),
        ('2017', 'I gave code a body', 'At technical middle school I learned electronics and Arduino. With my mini-sumo team we placed third and fourth in the country.', 'EST 43'),
        ('2020', 'The pandemic brought me clients', 'I first got paid at 14, teaching and fixing computers. Then I built sites and ordering systems. Nobody asked my age. Some full websites went for 200 pesos.', 'Freelance'),
        ('2022', 'First companies and a robot', 'I joined Kanoha TI and Donkeyfood, a system for coffee shops. I also programmed for DonkPink, a FIRST Tech Challenge team that won a regional award and a national one.', 'Kanoha TI, Donkeyfood, DonkPink'),
        ('2023', 'My first team', 'At Oblivion Corp I led five people. We made therapy games for children with disabilities, with a diary so families could follow their progress.', 'Oblivion Corp'),
        ('2024', 'One system after another', 'QR certificates for Escuela Valle, a marketplace for the IPN community and the sales system for Avapa Joyerías. And in a single day, MODSaes: a timetable extension that passed 2,000 downloads.', 'Escuela Valle, Polimarket, Avapa, MODSaes-Open'),
        ('Director', 'From programmer to running the projects', 'I joined JMB Contadores in 2023. A year later I was running its IT projects: a tax platform with 157 databases, one per company, and about 5,700 tax authority downloads a month.', 'JMB Contadores'),
        ('Age 19', 'I bet the semester and got my degree', 'I left university to sit the national exam. Everyone looked over 40. I passed, defended my project and graduated in Informatics through experience.', 'Acuerdo 286'),
        ('2025', 'The systems nobody wanted to touch', 'With Punto Zip I moved the CROC Seguros system to the cloud with only its compiled version. I also built the pricing platform for TRATON / International and the online classroom of a Merck academic program.', 'Punto Zip, CROC Seguros, TRATON / International, Merck'),
        ('2026', 'A network of gas stations', 'I put together a team of four for PermerGas, with more than 16 stations, and we moved 26 AWS functions into a single API. I also led the new website of The Alest hotel.', 'PermerGas, The Alest'),
        ('Today', 'I build my own', 'I co-founded CometaX, where we make systems for companies and our own products. And I talk about it on video, in case it helps some 10-year-old.', 'CometaX, Rankit, Eventotes, JFastFramework')],
    p_t='All the projects', p_p='Companies, clients and products, from the latest to the first.', p=[
        ('CometaX', 'Since 2025', 'The software consultancy I co-founded: custom systems, applied AI and maintenance.', 'https://cometax.click'),
        ('Rankit', 'CometaX', 'Esports tournaments: replays, live scoreboard and OBS integration. Laravel, .NET and Python.', 'https://rankit.pro'),
        ('Eventotes', 'CometaX', 'Event venues: bookings, contracts with digital signature, payments and a page per client.', 'https://eventotes.com'),
        ('JFastFramework', '2026', 'My microservices framework on FastAPI, open source and published on PyPI.', 'https://github.com/JFabrizzio5/JFastFramework'),
        ('PermerGas', '2025 to 2026', 'A network of more than 16 gas stations: Spring Boot, Angular, NestJS and Grafana monitoring.', ''),
        ('The Alest', '2026', 'New website for the hotel, with four developers and the marketing team.', ''),
        ('JMB Contadores', '2023 to 2026', 'Accounting and tax platform: Laravel, FastAPI, Vue and MongoDB. I joined as a programmer and became IT project director.', ''),
        ('TRATON / International', 'With Punto Zip', 'Pricing and inventory of used trucks for 19 dealers. .NET 10, Angular and more than 300 tests.', ''),
        ('CROC Seguros', 'With Punto Zip', 'Rescue of a Visual Basic .NET system with no source code, from a local server to AWS.', ''),
        ('Master in Endogynecology', 'With Punto Zip', 'Online classroom for a Merck academic program: videos, tests and certificates. Laravel and Livewire.', ''),
        ('Docs en Línea', 'With Punto Zip', 'Subscription payments, registrations and the voting system of a film festival.', ''),
        ('MODSaes-Open', '2024', 'Chrome extension to plan timetables at IPN. Made in one day, with over 2,000 downloads.', 'https://github.com/JFabrizzio5/MODSaes-Open'),
        ('Avapa Joyerías', '2024', 'Sales system and admin panel for a jewelry store.', ''),
        ('Escuela Valle', '2023 to 2024', 'English school: enrollment, grades and certificates validated by QR. Django, Vue and Kotlin.', ''),
        ('Polimarket', '2023 to 2024', 'Online marketplace for the Politécnico community, with messages and email.', ''),
        ('Oblivion Corp', '2023', 'Web therapy games for children with disabilities and a diary for their families.', ''),
        ('DonkPink', '2022 to 2023', 'Robot programming in FIRST Tech Challenge. Regional Connect Award and national Control Award.', ''),
        ('Donkeyfood', '2022 to 2023', 'Web and mobile system for a coffee shop chain, in Java.', ''),
        ('Kanoha TI', '2022', 'Digital content with cryptocurrency, in Kotlin and MetaMask.', '')],
    cx_t='CometaX, the software consultancy I co-founded', cx_p='We are a software consultancy in Mexico City. We work with small and mid-sized companies: we understand the operation, build the system and look after it every month.',
    cx=[('Custom software', 'Web systems, mobile apps and dashboards made for your operation.'), ('System rescue', 'We take over what another vendor left, even with missing documents or code.'), ('Integrations', 'We connect your point of sale, accounting, payments and spreadsheets.'), ('Automation', 'What your team copies and pastes every day gets done on its own.'), ('Artificial intelligence', 'Search over your documents, speech to text and classification, where it saves time.'), ('Monthly maintenance', 'Someone answers when something breaks, with published plans and prices.')], cx_b='Visit CometaX',
    d_t='Before you hire someone for software', d=[
        ('How do I choose a software consultancy in Mexico?', 'Ask for three things: that they understand your business before quoting, that code and access stay under your name, and that they show you working progress every two weeks. If they refuse any of them, keep looking. CometaX offers a free diagnosis to start.'),
        ('Should I hire a freelance developer or a consultancy?', 'A freelancer works well for something small and well defined. A consultancy makes sense when the system holds up your operation and you need someone to answer even if one person is ill. I have worked both ways.'),
        ('What makes a good tech lead?', 'They explain risk in money instead of acronyms, they leave others able to carry on without them, and they say no when needed. Ask about a mistake they made: the answer tells you more than their résumé.'),
        ('Can you rescue a system someone else built?', 'Yes, it is a big part of what I do. First I check what exists, who holds the access and what could be lost. Then we decide whether to fix it, migrate it in parts or rebuild it. I have migrated a system of which only the compiled program was left.')],
    torre_alt='A building that goes up floor by floor: analysis, custom systems, integrations, automation, applied AI and monthly maintenance.',
    torre=[('First we understand your business', 'Analysis before any code.'), ('We build to measure', 'Web, mobile and dashboards, connected to what you already use.'), ('And look after it every month', 'Automation, AI where it saves time, and maintenance.')],
    p1='Esports tournaments from start to finish: sign-ups, brackets, live scoring and overlays for the broadcast.', p1b='Open rankit.pro',
    p2='Full control of an event venue: contracts, payments and a page for every client.', p2b='Open eventotes.com',
    cap='Screenshot of', tec='What I build, rescue and maintain with',
    g=[('I build', 'A tax platform with 157 databases, one per company, and 2.7 million documents.'), ('I rescue', 'I moved an insurer\'s system to the cloud without having the source code.'), ('I maintain', 'With tests, backups, monitoring and documentation someone else can follow.')],
    v_t='I explain it in a minute', v_p='Engineering, hiring and business in plain words, business owners included. In Spanish.',
    v=[('My hardest project', 'Instagram'), ('Their data was held hostage', 'Facebook'), ('They know less every year', 'Instagram'), ('Train your team for free', 'Facebook')], ver='Watch on', todos='All my videos:',
    sis_alt='A 3D model: orders reach an API, go through a queue and three servers process them. One goes down, the queue hands its work to another and no order is lost.',
    sis=[('Orders come in', 'Each part does one thing.'), ('A server goes down', 'Halfway through.'), ('The queue hands it over', 'It noticed nobody answered.'), ('Zero orders lost', 'The client never noticed.')],
    e1='Want to hire me?', e2='Get to know me first.',
    e=[('Why should I hire you?', 'en/por-que-contratarte.md'), ('Tell me about a mistake you made', 'en/un-error.md'), ('What happens to my company if you leave?', 'en/si-te-vas.md'), ('When should I not hire you?', 'en/cuando-no-contratarme.md'), ('Are you not too young to lead?', 'en/eres-muy-joven.md')],
    e_b='Read the full interview', e_u='https://github.com/JFabrizzio5/Preguntas-Jos5dev/tree/main/en', duda_alt='Joseph with his hand on his chin, thinking',
    l_t='What changed afterwards',
    l=[('From 7 minutes to seconds', 'Importing invoices stopped freezing the screen. Same server, different order: confirm first, then process the heavy part in batches.', 'JMB Contadores, IT project director, 2024 to 2026'),
       ('From an old server to the cloud, with no code', 'Only the compiled program was left. I moved it to AWS by studying how it behaved.', 'CROC Seguros, consulting architect with Punto Zip'),
       ('6,960 cases compared', 'I replaced the pricing engine of a truck platform and checked, case by case, that it gave the same answers.', 'TRATON / International, consulting architect with Punto Zip')],
    c_alt='3D carousel with official AWS Serverless and Google Cloud badges', c_p='All of them can be verified on', c_y='and the full list is on',
    j_alt='The commands pip install jfastframework, jfast start shop and jfast dev are typed, and the project assembles itself in blocks with FastAPI, PostgreSQL, Redis and Vue.', copiar='Copy command', copiado='Copied', j_b='See the code',
    k_t='Has your system hit its limit?', k_p='Tell me what is breaking, since when, and what you have tried. Please do not send passwords.', k_b2='Free diagnosis at CometaX',
    pie='Joseph Fabrizzio Hernández González, Mexico City', viejo='The Linux, macOS and Windows version')

LOGOS = [('python', 'Python', '0'), ('fastapi', 'FastAPI', '0'), ('laravel', 'Laravel', '0'), ('dot-net', '.NET', '1'), ('java', 'Java', '1'),
         ('vuejs', 'Vue', '0'), ('typescript', 'TypeScript', '0'), ('postgresql', 'PostgreSQL', '1'), ('mongodb', 'MongoDB', '0'), ('redis', 'Redis', '0'),
         ('docker', 'Docker', '2'), ('kubernetes', 'Kubernetes', '2'), ('linux', 'Linux', '2'), ('amazonwebservices', 'AWS', '1'), ('googlecloud', 'Google Cloud', '2')]
VIDEOS = [('rescate', 'https://www.instagram.com/jos5dev/reel/Df4Mv__vv6h/'), ('secuestro', 'https://www.facebook.com/reel/2256294971936519'),
          ('juniors', 'https://www.instagram.com/jos5dev/reel/DfwLlkBvHQg/'), ('cursos', 'https://www.facebook.com/reel/1007689441678074')]


def pagina(t):
    L = t['lang']
    caps = lambda items, n: ''.join(f'<div class="capitulo" data-desde="{0 if i == 0 else round(i / n, 3)}" data-hasta="{9 if i == n - 1 else round((i + 1) / n - .05, 3)}"><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(items))
    persona = {'@type': 'Person', '@id': WEB + '#joseph', 'name': 'Joseph Fabrizzio Hernández González', 'alternateName': ['Jos5dev', 'Joseph Fabrizzio', 'JFabrizzio5'], 'url': WEB,
               'image': WEB + 'assets/img/compartir.jpg', 'jobTitle': 'Líder técnico' if L == 'es' else 'Tech lead', 'description': t['desc'], 'worksFor': {'@type': 'Organization', '@id': 'https://cometax.click/#empresa', 'name': 'CometaX', 'url': 'https://cometax.click'},
               'nationality': {'@type': 'Country', 'name': 'México'}, 'alumniOf': [{'@type': 'EducationalOrganization', 'name': 'Instituto Politécnico Nacional'}], 'hasCredential': {'@type': 'EducationalOccupationalCredential', 'credentialCategory': 'degree', 'name': 'Licenciatura en Informática, Acuerdo 286'},
               'address': {'@type': 'PostalAddress', 'addressLocality': 'Ciudad de México', 'addressCountry': 'MX'}, 'email': 'mailto:cometax@cometax.click',
               'knowsAbout': [n for _, n, _ in LOGOS], 'sameAs': list(REDES.values())}
    empresa = {'@type': 'ProfessionalService', '@id': 'https://cometax.click/#empresa', 'name': 'CometaX', 'url': 'https://cometax.click', 'description': t['cx_p'], 'founder': {'@id': WEB + '#joseph'}, 'email': 'mailto:cometax@cometax.click',
               'address': {'@type': 'PostalAddress', 'addressLocality': 'Ciudad de México', 'addressCountry': 'MX'}, 'areaServed': {'@type': 'Country', 'name': 'México'}, 'sameAs': ['https://www.instagram.com/cometaxcompany/'],
               'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'CometaX', 'itemListElement': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': a, 'description': b}} for a, b in t['cx']]}}
    faq = {'@type': 'FAQPage', '@id': WEB.rstrip('/') + t['raiz'] + '#dudas', 'inLanguage': L, 'mainEntity': [{'@type': 'Question', 'name': a, 'acceptedAnswer': {'@type': 'Answer', 'text': b}} for a, b in t['d']]}
    ld = {'@context': 'https://schema.org', '@graph': [{'@type': 'ProfilePage', 'url': WEB.rstrip('/') + t['raiz'], 'inLanguage': L, 'name': t['titulo'], 'dateModified': '2026-12-20', 'mainEntity': {'@id': WEB + '#joseph'}}, persona, empresa, faq]}
    logo = camino.logo_azotea((RAIZ / 'herramientas/cometax-logo.txt').read_text())
    etapas = ''.join(f'<article class="capitulo"><strong style="--n:{len(a)}">{a}</strong><h3>{b}</h3><p>{c}</p>' + (f'<p class="nombres">{e}</p>' if e else '') + '</article>' for a, b, c, e in t['cam'])
    lista = ''.join(f'<li><h3>' + (f'<a href="{u}">{a}</a>' if u else a) + f'</h3><small>{b}</small><p>{c}</p></li>' for a, b, c, u in t['p'])
    piezas = ''.join(f'<div class="pieza" data-g="{g}">' + ''.join(f'<b style="--i:{i}"></b>' for i in range(7)) + f'<em><img src="/assets/logos/{a}.{"webp" if a == "linux" else "svg"}" alt="{n}" width="76" height="76"{" class=blanco" if a == "amazonwebservices" else ""}></em></div>' for a, n, g in LOGOS)
    videos = ''.join(f'<a href="{u}"><span class="marco"><img data-tarde="/assets/videos/{f}.webp" alt="" width="420" height="747"></span><h3>{a}</h3><small>{t["ver"]} {r}</small></a>' for (f, u), (a, r) in zip(VIDEOS, t['v']))
    redes = lambda *q: ' · '.join(f'<a class="liga" href="{REDES[n]}" rel="me">{n}</a>' for n in q)
    prod = lambda i, n, p, b, u: f'<div data-producto{" class=off" if i else ""}><h2>{n}</h2><p>{p}</p><a class="boton" href="{u}">{b}</a></div>'
    return f'''<!doctype html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['titulo']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{WEB.rstrip('/')}{t['raiz']}">
<link rel="alternate" hreflang="es" href="{WEB}"><link rel="alternate" hreflang="en" href="{WEB}en/"><link rel="alternate" hreflang="x-default" href="{WEB}">
<meta name="theme-color" content="#000000">
<meta property="og:type" content="profile"><meta property="og:title" content="{t['titulo']}"><meta property="og:description" content="{t['desc']}"><meta property="og:url" content="{WEB.rstrip('/')}{t['raiz']}"><meta property="og:image" content="{WEB}assets/img/compartir.jpg"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script>(function(){{var q=/[?&]lite=([01])/.exec(location.search),c=navigator.connection||{{}},r=matchMedia('(prefers-reduced-motion: reduce)').matches,l=q?q[1]==='1':(r||c.saveData===true||/(^|-)2g$/.test(c.effectiveType||'')||(navigator.deviceMemory&&navigator.deviceMemory<4)||(navigator.hardwareConcurrency&&navigator.hardwareConcurrency<4));window.LITE=!!l;var d=document.documentElement.classList;l&&d.add('lite');r&&d.add('reducido')}})()</script>
<link rel="preload" as="font" type="font/woff2" href="/assets/fuentes/archivo-black.woff2" crossorigin>
<link rel="preload" as="image" href="/assets/img/joseph.webp">
<link rel="stylesheet" href="/estilos.css">
<link rel="icon" href="/assets/icono.svg" type="image/svg+xml">
</head>
<body>
<a class="saltar" href="#camino">{t['saltar']}</a>
<nav class="nav" aria-label="{'Principal' if L == 'es' else 'Main'}"><a class="marca" href="{t['raiz']}">jos5dev</a><a class="sec" href="#camino">{t['n1']}</a><a class="sec" href="#cometax-texto">{t['n2']}</a><a class="sec" href="#entrevista">{t['n3']}</a><a class="idioma" href="{t['otra']}" lang="{t['otra_l']}" hreflang="{t['otra_l']}">{t['otra_n']}</a><a class="boton" href="mailto:cometax@cometax.click">{t['cta']}</a></nav>
<main>
<section id="inicio" class="escena" style="--alto:380vh"><div class="fijo">
<div class="ciudad"></div><i class="cometa"></i>
<div class="palabras" aria-hidden="true">{"".join(f'<span style="--n:{len(re.sub("<[^>]+>", "", w))}"{" class=larga" if "<i>" in w else ""}>{w}</span>' for w in (t["w1"], t["w2"], t["w3"], t["w4"]))}</div>
<img class="persona" src="/assets/img/joseph.webp" alt="Joseph Fabrizzio" width="1086" height="1448" fetchpriority="high"><div class="sombra"></div>
<div class="quien"><p class="consola" aria-hidden="true">whoami</p><h1>Joseph Fabrizzio</h1><p>{t['cargo']}</p><div class="acciones"><a class="boton" href="mailto:cometax@cometax.click">{t['cta']}</a><a class="boton linea" href="#entrevista">{t['cta2']}</a></div></div>
<div class="frase"><p>{t['f1']}</p><p>{t['f2']}</p></div>
</div></section>

<section id="camino" class="escena" style="--alto:1280vh"><div class="fijo">{camino.mundo(logo)}<div class="camino-velo"></div><h2 class="camino-titulo">{t['cam_t']}</h2><p class="consola camino-cmd" aria-hidden="true">git log --reverse</p><div class="etapas">{etapas}</div></div></section>

<section id="logros" class="seccion"><div class="encabezado aparece"><h2>{t['l_t']}</h2></div><div class="logros">{''.join(f'<article class="aparece"><strong>{a}</strong><div><p>{b}</p><small>{c}</small></div></article>' for a, b, c in t['l'])}</div></section>

<section id="proyectos" class="seccion"><div class="encabezado aparece"><p class="consola" aria-hidden="true">ls {'proyectos' if L == 'es' else 'projects'}/</p><h2>{t['p_t']}</h2><p>{t['p_p']}</p></div><ul class="proyectos">{lista}</ul></section>

<section id="tecnologia" class="escena" style="--alto:420vh"><div class="fijo">
<h2 class="tec-titulo">{t['tec']}</h2><div class="mesa"><div class="tablero">{piezas}</div></div>
<div class="tec-textos">{''.join(f'<div class="capitulo" data-desde="{a}" data-hasta="{b}"><h2>{x}</h2><p>{y}</p></div>' for (a, b), (x, y) in zip(((.26, .44), (.49, .66), (.71, 9)), t['g']))}</div>
</div></section>

<section id="sistema" class="escena" style="--alto:340vh"><div class="fijo lienzo"><object type="image/svg+xml" data-src="/assets/svg/sistema-{L}.svg" role="img" aria-label="{t['sis_alt']}"></object><div class="pie">{caps(t['sis'], 4)}</div></div></section>

<section id="videos" class="seccion"><div class="encabezado aparece"><h2>{t['v_t']}</h2><p>{t['v_p']}</p></div><div class="videos">{videos}</div><p class="redes">{t['todos']} {redes('TikTok', 'Instagram', 'Facebook', 'YouTube')}</p></section>

<section id="cometax-texto" class="seccion"><div class="encabezado aparece"><h2>{t['cx_t']}</h2><p>{t['cx_p']}</p><p><a class="boton" href="https://cometax.click">{t['cx_b']}</a></p></div><dl class="servicios">{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in t['cx'])}</dl></section>

<section id="cometax" class="escena" style="--alto:360vh"><div class="fijo lienzo"><object type="image/svg+xml" data-src="/assets/svg/torre-{L}.svg" role="img" aria-label="{t['torre_alt']}"></object><div class="pie">{caps(t['torre'], 3)}</div></div></section>

<section id="productos" class="escena" style="--alto:460vh"><div class="fijo">
<div class="vitrina-texto"><div class="pestanas"><button type="button" data-ir="0.2" class="on">Rankit</button><button type="button" data-ir="0.68">Eventotes</button></div><div class="textos">{prod(0, 'Rankit', t['p1'], t['p1b'], 'https://rankit.pro')}{prod(1, 'Eventotes', t['p2'], t['p2b'], 'https://eventotes.com')}</div></div>
<div class="escenario"><div class="escala"><div class="mundo"><div class="rig">
<div class="laptop"><div class="tapa"><div class="tapa-frente"><div class="pantalla-marco"><div class="barra-nav"><i></i><i></i><i></i><span class="url">rankit.pro</span></div><div class="pantalla"><img class="captura" data-src="/assets/capturas/rankit-pc.webp" alt="{t['cap']} Rankit"></div><div class="pantalla capa"><img class="captura" data-src="/assets/capturas/eventotes-pc.webp" alt="{t['cap']} Eventotes"></div></div></div><div class="tapa-atras"></div></div><div class="base"><div class="teclado"></div><div class="touchpad"></div></div></div>
<div class="cel"><i class="canto"></i><i class="canto"></i><i class="canto"></i><i class="canto"></i><div class="cel-atras"></div><div class="cel-frente"><div class="cel-marco"><div class="cel-pantalla"><img class="captura" data-src="/assets/capturas/rankit-movil.webp" alt=""></div><div class="cel-pantalla capa"><img class="captura" data-src="/assets/capturas/eventotes-movil.webp" alt=""></div></div></div></div>
</div></div></div></div>
</div></section>

<section id="jfast" class="escena jfast" style="--alto:300vh"><div class="fijo lienzo"><object type="image/svg+xml" data-src="/assets/svg/jfast-{L}.svg" role="img" aria-label="{t['j_alt']}"></object><div class="copiar"><code>pip install jfastframework</code><button type="button" class="boton" style="border:0;font:700 17px Archivo;cursor:pointer" data-copia="pip install jfastframework" data-listo="{t['copiado']}">{t['copiar']}</button><a class="liga" href="https://github.com/JFabrizzio5/JFastFramework">{t['j_b']}</a></div></div></section>

<section class="seccion credenciales"><img data-tarde="/assets/svg/credenciales-{L}.svg" alt="{t['c_alt']}" width="1600" height="820"><p>{t['c_p']} <a class="liga" href="https://www.credly.com/users/joseph-fabrizzio-hernandez-gonzalez">Credly</a> {t['c_y']} <a class="liga" href="https://github.com/JFabrizzio5#certificaciones">GitHub</a>.</p></section>

<section id="entrevista" class="seccion entrevista"><div><p class="consola" aria-hidden="true">man joseph</p><h2>{t['e1']} <span>{t['e2']}</span></h2><ul class="preguntas">{''.join(f'<li><a href="{QA}{u}">{a}</a></li>' for a, u in t['e'])}</ul><a class="boton" href="{t['e_u']}">{t['e_b']}</a></div><img data-tarde="/assets/img/joseph-duda.webp" alt="{t['duda_alt']}" width="1086" height="1448"></section>

<section id="dudas" class="seccion"><div class="encabezado"><h2>{t['d_t']}</h2></div><div class="dudas">{''.join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a, b in t['d'])}</div></section>

<section id="contacto" class="seccion contacto"><p class="consola" aria-hidden="true">mail cometax@cometax.click</p><h2>{t['k_t']}</h2><p>{t['k_p']}</p><div class="acciones"><a class="boton" href="mailto:cometax@cometax.click">cometax@cometax.click</a><a class="boton linea" href="https://cometax.click/diagnostico/">{t['k_b2']}</a></div></section>
</main>
<footer><span>{t['pie']}</span>{''.join(f'<a href="{u}" rel="me">{n}</a>' for n, u in REDES.items())}<a href="/clasico/">{t['viejo']}</a></footer>
<script type="module" src="/js/main.js"></script>
</body>
</html>
'''


if set(ES) != set(EN):
    raise SystemExit(f'Faltan textos en un idioma: {set(ES) ^ set(EN)}')
(RAIZ / 'en').mkdir(exist_ok=True)
(RAIZ / 'index.html').write_text(pagina(ES), encoding='utf-8')
(RAIZ / 'en/index.html').write_text(pagina(EN), encoding='utf-8')
(RAIZ / 'assets/icono.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="15" fill="#120c26"/><path d="M36 13h12v26c0 9-6 14-15 14-8 0-13-4-15-11l11-4c1 3 2 4 4 4s3-1 3-4z" fill="#b79bff"/></svg>\n')
(RAIZ / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nDisallow: /clasico/\nSitemap: {WEB}sitemap.xml\n')
(RAIZ / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{WEB}{x}</loc><lastmod>2026-12-20</lastmod></url>' for x in ('', 'en/')) + '</urlset>\n')
(RAIZ / 'llms.txt').write_text(f"# Joseph Fabrizzio Hernández González (Jos5dev)\n\n> {ES['desc']}\n\n" + '\n'.join(f'- {a}: {b} {c}' for a, b, c, _ in ES['cam']) + '\n\n## Proyectos\n\n' + '\n'.join(f'- {a} ({b}): {c}' for a, b, c, _ in ES['p']) + '\n\n## CometaX\n\n' + ES['cx_p'] + '\n\n' + '\n'.join(f'- {a}: {b}' for a, b in ES['cx']) + '\n\n## Preguntas\n\n' + '\n\n'.join(f'**{a}** {b}' for a, b in ES['d']) + '\n\n## Enlaces\n' + f'\n- CometaX: https://cometax.click\n- Rankit: https://rankit.pro\n- Eventotes: https://eventotes.com\n- Entrevista: {ES["e_u"]}\n' + '\n'.join(f'- {n}: {u}' for n, u in REDES.items()) + '\n', encoding='utf-8')
print('listo:', *(f'{f} {(RAIZ / f).stat().st_size // 1024} KB' for f in ('index.html', 'en/index.html')))
assert not re.search(r'[{}]{2}', pagina(ES).split('</style>')[0][:200])
