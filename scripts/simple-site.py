"""Rebuild the public pages in the simple /start look. Reads the previous pages from git (BASE), writes docs/.
Run: python3 scripts/simple-site.py   Tracking, consent and price-by-country scripts are carried over unchanged, minus old market prices."""
import html, json, re, subprocess
from pathlib import Path
BASE = "897f066"
ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
APP = "https://app.babyrock.ai"
esc = lambda s: html.escape(s, quote=False)

def old(path):
    return subprocess.run(["git", "show", f"{BASE}:docs/{path}"], cwd=ROOT, check=True, capture_output=True, text=True).stdout
FR_CONSENT = (("We use Google Analytics and a Meta pixel to understand which pages people visit and to measure our ads. You can accept or refuse.", "Nous utilisons Google Analytics et un pixel Meta pour savoir quelles pages sont consultées et mesurer nos publicités. Vous pouvez accepter ou refuser."),
              ('aria-label="Accept">Accept<', 'aria-label="Accepter">Accepter<'), ('aria-label="Refuse">Refuse<', 'aria-label="Refuser">Refuser<'))
def write(path, text):
    if path.startswith("fr/"):  # the cookie banner comes from the English skeleton: say it in French
        for a, b in FR_CONSENT: text = text.replace(a, b)
    p = DOCS / path; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text, encoding="utf-8")
def once(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:90]); return s.replace(a, b)

G = '<svg width="20" height="20" viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.5 0 6.6 1.2 9 3.5l6.7-6.7C35.6 2.4 30.2 0 24 0 14.6 0 6.6 5.4 2.6 13.3l7.8 6.1C12.3 13.6 17.7 9.5 24 9.5z"/><path fill="#4285F4" d="M46.1 24.5c0-1.6-.1-3.1-.4-4.5H24v9h12.4c-.5 2.9-2.2 5.4-4.6 7l7.4 5.8c4.3-4 6.9-9.9 6.9-17.3z"/><path fill="#FBBC05" d="M10.4 28.6A14.5 14.5 0 0 1 9.5 24c0-1.6.3-3.2.8-4.6l-7.8-6.1A24 24 0 0 0 0 24c0 3.9.9 7.5 2.6 10.7l7.8-6.1z"/><path fill="#34A853" d="M24 48c6.5 0 11.9-2.1 15.9-5.8l-7.4-5.8c-2.1 1.4-4.8 2.3-8.5 2.3-6.3 0-11.7-4.1-13.6-9.9l-7.8 6.1C6.6 42.6 14.6 48 24 48z"/></svg>'
I = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r=".8" fill="currentColor"/></svg>'
PRICE = {"google": (19, 17), "instagram": (29, 26), "both": (39, 35)}
MARK = {"google": G, "instagram": I, "both": G + I}
PAGES = {  # key: (en path, es path, fr path)
    "home": ("", "es/", "fr/"), "google": ("google/", "es/google/", "fr/google/"), "instagram": ("instagram/", "es/instagram/", "fr/instagram/"),
    "pricing": ("pricing/", "es/precios/", "fr/tarifs/"), "how": ("how-it-works/", "es/como-funciona/", "fr/comment-ca-marche/"), "about": ("about/", "es/nosotros/", "fr/qui-sommes-nous/"),
    "why": ("why-it-works/", "es/por-que-funciona/", "fr/pourquoi-ca-marche/"), "guides": ("respond-to-google-reviews/", "es/blog/", None),
}
LANGS = ("en", "es", "fr"); NAME = {"en": "English", "es": "Español", "fr": "Français"}; LOCALE = {"en": "en_GB", "es": "es_ES", "fr": "fr_FR"}
def P(key, lang): return PAGES[key][LANGS.index(lang)]

T = {
"en": {
  "signin": "Sign in", "footer": ["Google", "Instagram", "Pricing", "How it works", "Why it works", "About", "Investors", "Terms", "Privacy", "Cookies", "Legal notice"],
  "other": "Español", "cookies": "Cookie settings",
  "legal": "BabyRock is a product of BabyFactory LTD, a UK company (number 17523851). Not affiliated with Google or Meta.",
  "ask": "What do you want us to manage for you?", "unsure": "Need help? Let us help you start",
  "choice": {"both": ("Google and Instagram", "Reviews, profile, comments, posts"), "google": ("Google", "Reviews and profile"), "instagram": ("Instagram", "Comments and posts")},
  "free": "30 days free, then {p}/month", "start": "Start 30 days free", "then": "Then {p}/month. Cancel anytime.",
  "ai": "Your AI assistant on WhatsApp", "example": "Example conversation",
  "chat": {
    "review": ("from Lucía. I replied for you:", "Thank you so much, Lucía! See you at breakfast soon."),
    "low": ("from Pablo: 15-minute wait. I wrote a reply. Shall I publish it?", "Yes, publish"),
    "comment": ("New comment from Carmen: “What time do you open on Sunday?” I replied:", "From 8:00 to 14:00. See you then!"),
    "photo": ("Our cheesecake is back", "A slice of berry cheesecake"),
    "post": ("Your post is ready for {where}:", "Our berry cheesecake is back from today. Come early, it goes fast.", "Publish it?", "Publish"),
    "where": {"both": "Google and Instagram", "instagram": "Instagram"},
    "booking": ("Instagram booking", "Table for 4, Saturday 21:00, from Marta. Confirm?", "Confirm", "Another time")},
  "get": "What you get", "end": "More engaged customers and a healthier business.", "more": "Learn more", "faq": "Good to know",
  "q": {
    "install": ("Do I need to install anything?", "No. You talk to us on WhatsApp, through Rosalia, your AI assistant. There is a web dashboard too."),
    "tone": ("Will replies sound like me?", "Yes. Tell us your tone once, and change any reply whenever you like."),
    "after": ("What happens after the 30 days?", "Your plan starts at the price you saw. Cancel before then and you pay nothing."),
    "who": ("Is this from Google or Meta?", "No. BabyRock is an independent company. You connect through their own sign-in, and we never see your password."),
    "low": ("Do you answer bad reviews on your own?", "No. Replies to 1 to 3-star reviews come to you on WhatsApp first."),
    "limit": ("Is there a limit on review replies?", "No. Every new review gets an answer."),
    "noprofile": ("My business isn’t on Google Maps yet. Can I start?", "You need a Google Business Profile first. <a href=\"/add-business-to-google-maps/\">Here is how to add your business</a>."),
    "igtype": ("Which Instagram accounts work?", "Professional accounts, business or creator. Switching is free in Instagram’s settings."),
    "own": ("Can I keep posting myself?", "Yes. We work alongside you and never delete what you post."),
    "neg": ("What about negative comments?", "They come to you on WhatsApp instead of getting an automatic reply."),
    "contract": ("Is there a contract?", "No. Plans renew each month. Cancel anytime from your dashboard."),
    "tax": ("Is the price final?", "Yes, no tax is added. Businesses in the UK pay in pounds, everyone else in euros."),
    "change": ("Can I change plan later?", "Yes, from your dashboard, whenever you like."),
    "twice": ("Do I need a card?", "Yes, to start the 30 days. You pay €0 today. One free trial per account.")},
  "home": {"title": "Google reviews and Instagram, managed for you | BabyRock", "desc": "We answer your Google reviews and Instagram comments and turn your photos into posts. You stay in control on WhatsApp. 30 days free.",
    "h1": "Your Google and Instagram, managed for you", "sub": "We answer your reviews and comments and turn your photos into posts. You stay in control on WhatsApp.",
    "h2": "We do the work. You say yes.", "p": "We answer good reviews for you. Anything sensitive, and every post, waits for your OK.",
    "ticks": ["30 days free", "Cancel anytime", "Nothing to install"],
    "get": [("⭐", "Reviews and comments answered", "In your tone, on Google and Instagram, including Google reviews from your last 2 months."), ("📸", "Posts and Stories from your photos", "Send a photo on WhatsApp. We write the post, you tap Publish."),
            ("📅", "Bookings from Instagram", "Customers book in your DMs. You confirm with one tap, and we remind them before they come."), ("🛍️", "Orders from Instagram", "Pick-up orders arrive in WhatsApp with the details. You accept, we reply to the customer."),
            ("🕒", "A profile that stays right", "Holiday hours, phone, photos on Google. Just tell us."), ("💬", "All from WhatsApp", "Nothing to install. Anything sensitive waits for your OK.")]},
  "google": {"title": "Google Business Profile management from WhatsApp | BabyRock", "desc": "We answer every Google review, publish your photos and keep your hours right. You stay in control on WhatsApp. 30 days free, then from €19 a month.",
    "h1": "Your Google profile and reviews, managed for you", "sub": "We answer every review and keep your profile up to date. You stay in control on WhatsApp.",
    "get": [("Every review answered", "In your tone, with no monthly limit, including your last 2 months. You approve replies to 1 to 3 stars."), ("Posts and photos", "Up to 30 posts and 30 photos a month, made from your own pictures."), ("Hours, phone and details", "Changed when you ask, holidays included. Ask for your views, calls and directions anytime.")]},
  "instagram": {"title": "Instagram management from WhatsApp | BabyRock", "desc": "We answer Instagram comments in your tone and turn your photos into posts and Stories. You stay in control on WhatsApp. 30 days free.",
    "h1": "Your Instagram, managed for you", "sub": "We answer your comments and turn your photos into posts and Stories. You stay in control on WhatsApp.",
    "get": [("Comments answered", "In your tone. Anything negative comes to you first."), ("Posts and Stories from your photos", "Up to 30 posts and 60 Stories a month. We write them, you tap Publish."), ("Ideas and results", "What to share this week and on special dates, and which posts worked.")]},
  "pricing": {"title": "BabyRock pricing: Google, Instagram or both, 30 days free", "desc": "Google €19, Instagram €29, both €39 a month. 30 days free, cancel anytime. Final price, no tax added.",
    "h1": "30 days free on every plan", "sub": "€0 today. Cancel before the 30 days end and you pay nothing.", "h2": "What’s included",
    "inc": [("Google", G, ["Replies to every review", "You approve replies to 1 to 3 stars", "Your last 2 months answered", "30 posts and 30 photos a month", "Hours and details kept right", "Views, calls and directions"]), ("Instagram", I, ["Replies to comments", "Negative comments sent to you", "30 posts and 60 Stories a month", "Post ideas for the week and special dates", "Reach and followers"]), ("Every plan", "", ["Rosalia, your AI assistant, on WhatsApp", "Web dashboard", "Your tone, changed whenever you like"])]},
  "how": {"title": "How BabyRock works: choose, connect, start | BabyRock", "desc": "Choose Google, Instagram or both, connect with their official sign-in and start 30 days free. Then we work while you run your business.",
    "h1": "Three steps, then we do the work", "sub": "You run your business. We look after your Google and Instagram.",
    "steps": [("Choose", "Google, Instagram or both."), ("Connect", "With Google’s or Instagram’s own sign-in. We never see your password."), ("Start 30 days free", "Add a card, pay €0 today and say hello to Rosalia, your AI assistant, on WhatsApp.")],
    "h2": "What we do, and what waits for you", "lists": [("We do it for you", ["Replies to 4 and 5-star reviews", "Replies to friendly comments", "Ideas and reminders for special dates"]), ("We ask you first", ["Replies to 1 to 3-star reviews", "Negative or sensitive comments", "Every post and Story", "Changes to your hours, phone or details"])]},
  "about": {"title": "About BabyRock: who manages your Google and Instagram", "desc": "BabyRock is made by BabyFactory LTD, a UK company. We look after your Google profile and your Instagram, and you stay in control on WhatsApp.", "h1": "Who we are",
    "body": [("Benjamin Pommeraud, founder", "Shop owners, restaurant owners, salon owners: they’re brilliant at what they do, but nobody has the time to be great at their craft and run their own marketing. Big brands have teams for that. BabyRock does it for everyone else."),
      ("What we do", "We answer reviews and comments in your customer’s language, turn your photos into posts and Stories, suggest what to post and keep your hours and details right. You talk to us on WhatsApp through Rosalia, your AI assistant, day and night."),
      ("You stay in control", "We answer good reviews and friendly comments so you don’t have to. Anything sensitive waits for your OK. Change or switch off anything, anytime."),
      ("The company", "BabyRock is a product of BabyFactory LTD, registered in the UK, company number 17523851. Write to us at contact@babyrock.ai.")]},
  "guide": {"h": "Or let us do it for you", "p": "We answer your reviews, publish your photos and keep your hours right. You stay in control on WhatsApp."},
},
"es": {
  "signin": "Entrar", "footer": ["Google", "Instagram", "Precios", "Cómo funciona", "Por qué funciona", "Quiénes somos", "Inversores", "Términos", "Privacidad", "Cookies", "Aviso legal"],
  "other": "English", "cookies": "Configurar cookies",
  "legal": "BabyRock es un producto de BabyFactory LTD, empresa del Reino Unido (número 17523851). Sin relación con Google ni Meta.",
  "ask": "¿Qué quieres que gestionemos por ti?", "unsure": "¿Necesitas ayuda? Te ayudamos a empezar",
  "choice": {"both": ("Google e Instagram", "Reseñas, perfil, comentarios y posts"), "google": ("Google", "Reseñas y perfil"), "instagram": ("Instagram", "Comentarios y posts")},
  "free": "30 días gratis, luego {p}/mes", "start": "Empezar 30 días gratis", "then": "Luego {p}/mes. Cancela cuando quieras.",
  "ai": "Tu asistente de IA en WhatsApp", "example": "Conversación de ejemplo",
  "chat": {
    "review": ("de Lucía. He respondido por ti:", "¡Muchas gracias, Lucía! Te esperamos pronto para desayunar."),
    "low": ("de Pablo: 15 minutos de espera. He preparado una respuesta. ¿La publico?", "Sí, publícala"),
    "comment": ("Comentario nuevo de Carmen: «¿A qué hora abrís el domingo?» He respondido:", "De 8:00 a 14:00. ¡Te esperamos!"),
    "photo": ("Ha vuelto nuestra tarta de queso", "Una porción de tarta de queso con frutos rojos"),
    "post": ("Tu publicación para {where} está lista:", "Desde hoy vuelve nuestra tarta de queso con frutos rojos. Ven pronto, que vuela.", "¿La publico?", "Publicar"),
    "where": {"both": "Google e Instagram", "instagram": "Instagram"},
    "booking": ("Reserva por Instagram", "Mesa para 4, sábado a las 21:00, de Marta. ¿La confirmo?", "Confirmar", "Otra hora")},
  "get": "Qué consigues", "end": "Clientes más implicados y un negocio más sano.", "more": "Saber más", "faq": "Bueno saberlo",
  "q": {
    "install": ("¿Tengo que instalar algo?", "No. Hablas con nosotros por WhatsApp, a través de Rosalia, tu asistente de IA. También tienes un panel web."),
    "tone": ("¿Las respuestas sonarán a mí?", "Sí. Dinos tu tono una vez y cambia cualquier respuesta cuando quieras."),
    "after": ("¿Qué pasa después de los 30 días?", "Tu plan empieza al precio que has visto. Si cancelas antes, no pagas nada."),
    "who": ("¿Esto es de Google o de Meta?", "No. BabyRock es una empresa independiente. Te conectas con su propio inicio de sesión y nunca vemos tu contraseña."),
    "low": ("¿Respondéis solos a las malas reseñas?", "No. Las respuestas a reseñas de 1 a 3 estrellas te llegan antes por WhatsApp."),
    "limit": ("¿Hay un límite de respuestas a reseñas?", "No. Cada reseña nueva recibe respuesta."),
    "noprofile": ("Mi negocio aún no está en Google Maps. ¿Puedo empezar?", "Antes necesitas un perfil de empresa en Google. <a href=\"/es/registrar-negocio-google-maps/\">Aquí te explicamos cómo crearlo</a>."),
    "igtype": ("¿Qué cuentas de Instagram sirven?", "Las profesionales, de empresa o de creador. Cambiar es gratis en los ajustes de Instagram."),
    "own": ("¿Puedo seguir publicando yo?", "Sí. Trabajamos a tu lado y nunca borramos lo que publicas."),
    "neg": ("¿Y los comentarios negativos?", "Te llegan por WhatsApp en lugar de recibir una respuesta automática."),
    "contract": ("¿Hay permanencia?", "No. El plan se renueva cada mes. Cancela cuando quieras desde tu panel."),
    "tax": ("¿El precio es final?", "Sí, no se añaden impuestos. Los negocios del Reino Unido pagan en libras y el resto en euros."),
    "change": ("¿Puedo cambiar de plan después?", "Sí, desde tu panel, cuando quieras."),
    "twice": ("¿Necesito una tarjeta?", "Sí, para empezar los 30 días. Hoy pagas 0 €. Una prueba gratis por cuenta.")},
  "home": {"title": "Tu perfil de Google e Instagram, gestionados | BabyRock", "desc": "Respondemos tus reseñas de Google y tus comentarios de Instagram y convertimos tus fotos en publicaciones. Tú decides por WhatsApp. 30 días gratis.",
    "h1": "Tu Google y tu Instagram, gestionados para ti", "sub": "Respondemos tus reseñas y comentarios y convertimos tus fotos en publicaciones. Tú decides por WhatsApp.",
    "h2": "Nosotros trabajamos. Tú dices que sí.", "p": "Respondemos las buenas reseñas por ti. Lo delicado, y cada publicación, espera tu OK.",
    "ticks": ["30 días gratis", "Cancela cuando quieras", "Nada que instalar"],
    "get": [("⭐", "Reseñas y comentarios respondidos", "Con tu tono, en Google e Instagram, incluidas las reseñas de Google de los últimos 2 meses."), ("📸", "Publicaciones y Stories con tus fotos", "Envía una foto por WhatsApp. Escribimos el texto y tú tocas Publicar."),
            ("📅", "Reservas por Instagram", "Tus clientes reservan por mensaje directo. Confirmas con un toque y les recordamos la cita antes de venir."), ("🛍️", "Pedidos por Instagram", "Los pedidos para recoger te llegan por WhatsApp con todos los detalles. Tú aceptas y respondemos al cliente."),
            ("🕒", "Un perfil siempre al día", "Horarios de festivos, teléfono, fotos en Google. Solo tienes que decírnoslo."), ("💬", "Todo desde WhatsApp", "Nada que instalar. Lo delicado espera tu OK.")]},
  "google": {"title": "Gestión de tu perfil de Google desde WhatsApp | BabyRock", "desc": "Respondemos cada reseña de Google, publicamos tus fotos y mantenemos tu horario al día. Tú decides por WhatsApp. 30 días gratis.",
    "h1": "Tu perfil y tus reseñas de Google, gestionados", "sub": "Respondemos cada reseña y mantenemos tu perfil al día. Tú decides por WhatsApp.",
    "get": [("Cada reseña, respondida", "Con tu tono y sin límite mensual, incluidos los últimos 2 meses. Tú apruebas las respuestas a 1, 2 y 3 estrellas."), ("Publicaciones y fotos", "Hasta 30 publicaciones y 30 fotos al mes, con tus propias imágenes."), ("Horario, teléfono y datos", "Los cambiamos cuando nos lo pides, también en festivos. Pregunta por tus visitas, llamadas y rutas cuando quieras.")]},
  "instagram": {"title": "Gestión de Instagram desde WhatsApp | BabyRock", "desc": "Respondemos tus comentarios de Instagram con tu tono y convertimos tus fotos en publicaciones y Stories. Tú decides por WhatsApp. 30 días gratis.",
    "h1": "Tu Instagram, gestionado", "sub": "Respondemos tus comentarios y convertimos tus fotos en publicaciones y Stories. Tú decides por WhatsApp.",
    "get": [("Comentarios respondidos", "Con tu tono. Si algo es negativo, te llega a ti primero."), ("Publicaciones y Stories con tus fotos", "Hasta 30 publicaciones y 60 Stories al mes. Las escribimos y tú tocas Publicar."), ("Ideas y resultados", "Qué compartir esta semana y en fechas especiales, y qué publicaciones funcionaron.")]},
  "pricing": {"title": "Precios de BabyRock: Google, Instagram o los dos", "desc": "Google 19 €, Instagram 29 €, Google e Instagram 39 € al mes. 30 días gratis, cancela cuando quieras. Precio final, sin impuestos añadidos.",
    "h1": "30 días gratis en todos los planes", "sub": "Hoy 0 €. Si cancelas antes de que acaben los 30 días, no pagas nada.", "h2": "Qué incluye",
    "inc": [("Google", G, ["Respuesta a cada reseña", "Tú apruebas las respuestas a 1, 2 y 3 estrellas", "Tus últimos 2 meses, respondidos", "30 publicaciones y 30 fotos al mes", "Horario y datos siempre al día", "Visitas, llamadas y rutas"]), ("Instagram", I, ["Respuesta a los comentarios", "Los negativos te llegan a ti", "30 publicaciones y 60 Stories al mes", "Ideas para la semana y fechas especiales", "Alcance y seguidores"]), ("Todos los planes", "", ["Rosalia, tu asistente de IA, en WhatsApp", "Panel web", "Tu tono, que cambias cuando quieras"])]},
  "how": {"title": "Cómo funciona BabyRock: elige, conecta y empieza | BabyRock", "desc": "Elige Google, Instagram o los dos, conéctate con su acceso oficial y empieza 30 días gratis. Nosotros trabajamos mientras llevas tu negocio.",
    "h1": "Tres pasos y nos ponemos a trabajar", "sub": "Tú llevas tu negocio. Nosotros cuidamos tu Google y tu Instagram.",
    "steps": [("Elige", "Google, Instagram o los dos."), ("Conecta", "Con el inicio de sesión de Google o de Instagram. Nunca vemos tu contraseña."), ("Empieza 30 días gratis", "Añade una tarjeta, paga 0 € hoy y saluda a Rosalia, tu asistente de IA, por WhatsApp.")],
    "h2": "Qué hacemos y qué espera tu OK", "lists": [("Lo hacemos por ti", ["Respuestas a reseñas de 4 y 5 estrellas", "Respuestas a comentarios amables", "Ideas y avisos de fechas especiales"]), ("Te preguntamos antes", ["Respuestas a reseñas de 1 a 3 estrellas", "Comentarios negativos o delicados", "Cada publicación y Story", "Cambios de horario, teléfono o datos"])]},
  "about": {"title": "Quiénes somos | BabyRock", "desc": "BabyRock es de BabyFactory LTD, empresa del Reino Unido. Cuidamos tu perfil de Google y tu Instagram, y tú decides por WhatsApp.", "h1": "Quiénes somos",
    "body": [("Benjamin Pommeraud, fundador", "Quien lleva una tienda, un restaurante o una peluquería es excelente en lo suyo, pero nadie tiene tiempo de dominar su oficio y además hacerse su propio marketing. Las grandes marcas tienen equipos para eso. BabyRock lo hace para todos los demás."),
      ("Qué hacemos", "Respondemos reseñas y comentarios en el idioma de tu cliente, convertimos tus fotos en publicaciones y Stories, te sugerimos qué publicar y mantenemos tu horario y tus datos al día. Hablas con nosotros por WhatsApp a través de Rosalia, tu asistente de IA, de día y de noche."),
      ("Tú tienes el control", "Respondemos las buenas reseñas y los comentarios amables para que tú no tengas que hacerlo. Lo delicado espera tu OK. Cambia o apaga lo que quieras, cuando quieras."),
      ("La empresa", "BabyRock es un producto de BabyFactory LTD, registrada en el Reino Unido con el número 17523851. Escríbenos a contact@babyrock.ai.")]},
  "guide": {"h": "O deja que lo hagamos por ti", "p": "Respondemos tus reseñas, publicamos tus fotos y mantenemos tu horario al día. Tú decides por WhatsApp."},
}}

# Every figure was read at its source on 12 Dec 2026. Keep the sample and the year next to the number.
BL = "https://www.brightlocal.com/research/local-consumer-review-survey/"
GB = "https://support.google.com/business/answer/10515606"
WHY = {
"en": {"title": "Why it works: what research says about reviews and engagement | BabyRock", "desc": "Published research on what happens when a business answers its reviews, keeps its Google profile complete and replies to its customers. Every number has its source.",
  "h1": "More engaged customers, a healthier business", "sub": "What published research says about the work we do for you.",
  "groups": [
   ("Answer your reviews", [
     ("80%", "of people say they’re likely to use a business that answers all its reviews.", "BrightLocal, 2026. Survey of 1,002 US adults.", BL),
     ("89%", "expect owners to answer their reviews.", "BrightLocal, 2026. Survey of 1,002 US adults.", BL),
     ("+12%", "more reviews, and ratings up by 0.12 stars, for hotels that started replying.", "Proserpio and Zervas, Marketing Science, 2017. Hotels on TripAdvisor.", "https://doi.org/10.1287/mksc.2017.1043")]),
   ("Better ratings, more sales", [
     ("5 to 9%", "more revenue for each extra star.", "Michael Luca, Harvard Business School, 2016. Restaurants on Yelp.", "https://econpapers.repec.org/RePEc:hbs:wpaper:12-016"),
     ("49%", "more often fully booked with an extra half star.", "Anderson and Magruder, The Economic Journal, 2012. San Francisco restaurants on Yelp.", "https://doi.org/10.1111/j.1468-0297.2012.02512.x")]),
   ("Keep your Google profile complete", [
     ("70%", "more likely to visit a business with a complete profile.", "Google Business Profile Help.", GB),
     ("50%", "more likely to consider buying from it.", "Google Business Profile Help.", GB),
     ("2.7 times", "more likely to see it as a reputable business.", "Google Business Profile Help.", GB)]),
   ("Talk with your customers on social media", [
     ("73%", "say they’ll buy from a competitor if a brand doesn’t answer them.", "Sprout Social. Survey of social media users.", "https://sproutsocial.com/insights/social-media-statistics/"),
     ("20 to 40%", "more spent by customers who engage with a company on social media.", "Bain &amp; Company, 2011. Survey of more than 3,000 people.", "https://www.bain.com/insights/putting-social-media-to-work/")])],
  "note": "These are independent studies of other businesses, not BabyRock results. Yours will depend on your business."},
"es": {"title": "Por qué funciona: qué dicen los estudios sobre reseñas y clientes | BabyRock", "desc": "Estudios publicados sobre qué ocurre cuando un negocio responde sus reseñas, completa su perfil de Google y contesta a sus clientes. Cada cifra, con su fuente.",
  "h1": "Clientes más implicados, un negocio más sano", "sub": "Qué dicen los estudios publicados sobre el trabajo que hacemos por ti.",
  "groups": [
   ("Responde tus reseñas", [
     ("80 %", "de las personas dice que probablemente elegiría un negocio que responde todas sus reseñas.", "BrightLocal, 2026. Encuesta a 1.002 adultos de EE. UU.", BL),
     ("89 %", "espera que el dueño responda a sus reseñas.", "BrightLocal, 2026. Encuesta a 1.002 adultos de EE. UU.", BL),
     ("+12 %", "de reseñas, y 0,12 estrellas más de nota, en los hoteles que empezaron a responder.", "Proserpio y Zervas, Marketing Science, 2017. Hoteles en TripAdvisor.", "https://doi.org/10.1287/mksc.2017.1043")]),
   ("Mejor nota, más ventas", [
     ("5 a 9 %", "más de ingresos por cada estrella adicional.", "Michael Luca, Harvard Business School, 2016. Restaurantes en Yelp.", "https://econpapers.repec.org/RePEc:hbs:wpaper:12-016"),
     ("49 %", "más a menudo con todo reservado gracias a media estrella más.", "Anderson y Magruder, The Economic Journal, 2012. Restaurantes de San Francisco en Yelp.", "https://doi.org/10.1111/j.1468-0297.2012.02512.x")]),
   ("Ten tu perfil de Google completo", [
     ("70 %", "más de probabilidades de que visiten un negocio con el perfil completo.", "Ayuda de Perfil de Empresa en Google.", GB),
     ("50 %", "más de probabilidades de que se planteen comprarle.", "Ayuda de Perfil de Empresa en Google.", GB),
     ("2,7 veces", "más probable que lo consideren un negocio de confianza.", "Ayuda de Perfil de Empresa en Google.", GB)]),
   ("Habla con tus clientes en redes", [
     ("73 %", "dice que comprará a un competidor si una marca no le contesta.", "Sprout Social. Encuesta a usuarios de redes sociales.", "https://sproutsocial.com/insights/social-media-statistics/"),
     ("20 a 40 %", "más gastan los clientes que interactúan con una empresa en redes.", "Bain &amp; Company, 2011. Encuesta a más de 3.000 personas.", "https://www.bain.com/insights/putting-social-media-to-work/")])],
  "note": "Son estudios independientes sobre otros negocios, no resultados de BabyRock. Los tuyos dependerán de tu negocio."},
}
import fr_copy  # French (added 14 Dec 2026): same keys, written natively
from ai_copy import AI as AI_PAGE, FOOT as AI_FOOT  # "Set up with your AI" page (16 Dec 2026), linked from every footer
T["fr"], WHY["fr"] = fr_copy.fr(G, I, BL, GB)
for _l in T:
    T[_l]["why"] = WHY[_l]; _g = WHY[_l]["groups"]; _g.insert(0, _g.pop(1))  # sales first

def price(plan, lang):
    e, g = PRICE[plan]; eur = f"€{e}" if lang == "en" else f"{e} €"; gbp = f"£{g}" if lang == "en" else f"{g} £"
    return f'<span class="pr" data-eur="{eur}" data-gbp="{gbp}">{eur}</span>'
def link(lang, choice, campaign, content, source="babyrock.ai", medium="organic"):
    return f'{APP}/mini/signup?choice={choice}&amp;lang={lang}&amp;utm_source={source}&amp;utm_medium={medium}&amp;utm_campaign={campaign}&amp;utm_content={content}'
def langs(lang, alt=None):  # visible EN · ES · FR switch: same page in the other language when known, else that language's home
    alt = alt or {}
    a = lambda l: (f'<a href="{alt.get(l) or "/" + P("home", l)}" hreflang="{l}" lang="{l}" title="{NAME[l]}">{l.upper()}</a>' if l != lang
                   else f'<b aria-current="true" title="{NAME[l]}">{l.upper()}</b>')
    return f'<nav class="s-langs" aria-label="Language">{"".join(a(l) for l in LANGS)}</nav>'
def header(lang, alt=None):
    return (f'<header class="s-head"><div class="s-in"><a class="s-mark" href="/{P("home", lang)}" aria-label="BabyRock">BABY<b>ROCK</b></a>'
            f'<div class="s-right">{langs(lang, alt)}<a class="s-signin" href="{APP}/signin?lang={lang}">{T[lang]["signin"]}</a></div></div></header>')
def footer(lang, alt):  # alt: {other lang: url}, or one url for the other of en/es (old text pages)
    if isinstance(alt, str): alt = {("en" if lang == "es" else "es"): alt}
    k = lambda n: "/" + P(n, lang); pre = "" if lang == "en" else "/" + lang
    legal = [f"{pre}/cookies/", f"{pre}/legal-notice/"]
    hrefs = [k("google"), k("instagram"), k("pricing"), k("how"), k("why"), k("about"), "/investors/demos/", f"{APP}/legal/terms?lang={lang}", f"{APP}/legal/privacy?lang={lang}", *legal]
    links = "".join(f'<a href="{h}">{n}</a>' for h, n in zip(hrefs, T[lang]["footer"]))
    links += f'<a href="/{AI_PAGE[lang]["path"]}">{AI_FOOT[lang]}</a>'
    others = "".join(f'<a href="{u}" hreflang="{o}" lang="{o}">{NAME[o]}</a>' for o, u in alt.items())
    return (f'<footer class="s-foot"><div class="s-in"><nav>{links}{others}'
            f'<button type="button" data-br-ga-consent-open>{T[lang]["cookies"]}</button></nav><p>{T[lang]["legal"]}</p></div></footer>')
def choices(lang, campaign, only=("both", "google", "instagram")):
    t = T[lang]
    rows = "".join(f'<a class="s-choice" href="{link(lang, p, campaign, "choice-" + p)}" data-utm-own data-cta="choice-{p}"><strong>{MARK[p]}{t["choice"][p][0]}</strong>'
                   f'<span>{t["choice"][p][1]}</span><em>{t["free"].format(p=price(p, lang))}</em></a>' for p in only)
    return (f'<div class="s-choices" id="plans"><p class="s-ask">{t["ask"]}</p>{rows}'
            + help_line(lang, campaign) + '</div>')
HELP2 = {"en": ("Need help?", "Chat with us", "Ask your AI assistant"), "es": ("¿Necesitas ayuda?", "Habla con nosotros", "Pregunta a tu asistente de IA"),
         "fr": ("Besoin d’aide ?", "Écrivez-nous", "Demandez à votre assistant IA")}
def help_line(lang, campaign):  # two ways out when unsure: our help chat, or the owner's own AI (ChatGPT, Claude...) reading /setup-with-ai/
    q, us, ai = HELP2[lang]
    chat = f'<a href="{link(lang, "unsure", campaign, "choice-unsure")}" data-utm-own data-cta="choice-unsure">{us}</a>'
    mine = "" if campaign == "ai_setup" else f'<a href="/{AI_PAGE[lang]["path"]}" data-cta="help-ai">{ai}</a>'
    return f'<p class="s-help"><span>{q}</span>{chat}{mine}</p>'
def button(lang, plan, campaign, content, cta="hero", **kw):
    t = T[lang]
    return (f'<a class="s-btn" href="{link(lang, plan, campaign, content, **kw)}" data-utm-own data-cta="{cta}">{t["start"]}</a>'
            f'<p class="s-small">{t["then"].format(p=price(plan, lang))}</p>')
def chat(lang, *parts, where="both"):
    t = T[lang]; c = t["chat"]; star = lambda n: f'<span class="s-stars" role="img" aria-label="{n}/5">{"★" * n}</span>'
    c5, c2 = c["review"], c["low"]
    bits = {"review": f'<div class="s-msg">{star(5)} {c5[0]}<q>{c5[1]}</q></div>',
            "low": f'<div class="s-msg">{star(2)} {c2[0]}</div><div class="s-msg s-me">{c2[1]}</div>',
            "comment": f'<div class="s-msg">{c["comment"][0]}<q>{c["comment"][1]}</q></div>',
            "post": f'<div class="s-msg s-me s-pic"><img src="/assets/home/dessert.jpg" alt="{c["photo"][1]}" width="400" height="300" loading="lazy"><p>{c["photo"][0]}</p></div>'
                    f'<div class="s-msg">{c["post"][0].format(where=c["where"].get(where, ""))}<q>{c["post"][1]}</q>{c["post"][2]}</div><div class="s-msg s-me">{c["post"][3]}</div>',
            "booking": f'<div class="s-msg"><span class="s-tag">{c["booking"][0]}</span>{c["booking"][1]}<span class="s-btns"><b>{c["booking"][2]}</b><b>{c["booking"][3]}</b></span></div><div class="s-msg s-me">{c["booking"][2]}</div>'}
    return (f'<div class="s-chat"><div class="s-who"><img src="/assets/home/rosalia.jpg" alt="" width="52" height="52"><p><strong>Rosalia</strong><span>{t["ai"]}</span></p></div>'
            + "".join(bits[p] for p in parts) + f'<p class="s-small">{t["example"]}</p></div>')
def band(lang):
    t = T[lang]; return f'<div class="s-end"><p>{t["end"]}</p><a href="/{P("why", lang)}">{t["more"]}</a></div>'
def get(lang, page, end=True):
    t = T[lang]
    item = lambda i: f'<div><span class="s-ic" aria-hidden="true">{i[0]}</span><h3>{i[1]}</h3><p>{i[2]}</p></div>' if len(i) == 3 else f"<div><h3>{i[0]}</h3><p>{i[1]}</p></div>"
    return (f'<section><div class="s-in"><h2>{t["get"]}</h2><div class="s-three{" s-six" if len(t[page]["get"]) > 3 else ""}">' + "".join(item(i) for i in t[page]["get"])
            + "</div>" + (band(lang) if end else "") + "</div></section>")
def faq(lang, *keys):
    return (f'<section><div class="s-in"><h2>{T[lang]["faq"]}</h2><div class="s-faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in (T[lang]["q"][k] for k in keys)) + "</div></div></section>")
def faq_ld(lang, *keys):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in (T[lang]["q"][k] for k in keys)]}
def ticks(items): return '<ul class="s-ticks">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

PRICE_JS = """<script>(function(){var h=document.documentElement;function geo(){var c=h.getAttribute('data-price-country');if(c)[].forEach.call(document.querySelectorAll('.pr'),function(e){e.textContent=e.getAttribute(c==='GB'?'data-gbp':'data-eur')})}
if(window.MutationObserver)new MutationObserver(geo).observe(h,{attributes:true,attributeFilter:['data-price-country']});geo()})()</script>"""
def prices_fix(s):
    """One price everywhere (pounds in the UK), so the old market prices and the text-replacing rules go."""
    s, n = re.subn(r'"prices":\{.*?"taxWord":\{[^}]*\}\}', '"prices":{"bases":[],"eur":["",""],"byCountry":{"GB":["",""]},"eurCountries":["AT","BE","BG","HR","CY","CZ","DK","EE","FI","FR","DE","GR","HU","IE","IT","LV","LT","LU","MT","NL","PL","PT","RO","SK","SI","ES","SE","NO"],"taxWord":{"en":"","es":""}}', s)
    assert n <= 1, n; return s
def head_common(s):
    s = re.sub(r'<meta name="theme-color"[^>]*>\n?', "", s)
    return s.replace("</title>", '</title>\n<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">\n<meta name="theme-color" content="#171c20" media="(prefers-color-scheme: dark)">', 1)
def add_css(s): return once(s, "</head>", '<link rel="stylesheet" href="/css/simple.css?v=20261216b">\n</head>')

SITE = "https://www.babyrock.ai/"
def alternates(s, key, lang):
    """One canonical, og:url/locale and the three hreflang links (en, es, fr) plus x-default for this page."""
    s = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]*">\n?', "", s)
    links = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{P(key, l)}">\n' for l in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{SITE}{P(key, "en")}">\n'
    s = re.sub(r'<link rel="canonical" href="[^"]*">', lambda m: f'<link rel="canonical" href="{SITE}{P(key, lang)}">\n' + links.rstrip("\n"), s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{SITE}{P(key, lang)}">', s, count=1)
    s = re.sub(r'<meta property="og:locale" content="[^"]*">', f'<meta property="og:locale" content="{LOCALE[lang]}">', s, count=1)
    return re.sub(r'<html lang="[a-z]+"', f'<html lang="{lang}"', s, count=1)
def main_page(key, lang, body, *faq_keys):
    t = T[lang][key]; path = P(key, lang); alt = {l: "/" + P(key, l) for l in LANGS if l != lang}
    src = "en" if lang == "fr" else lang  # French pages start from the English page's skeleton
    if key == "why":  # new page: starts from the About page of the same language
        s = old(P("about", src) + "index.html")
        for a, b in (("es/nosotros/", "es/por-que-funciona/"), ("https://www.babyrock.ai/about/", "https://www.babyrock.ai/why-it-works/")): s = s.replace(a, b)
    else: s = old(P(key, src) + "index.html")
    s = alternates(s, key, lang)
    s = re.sub(r"<title>.*?</title>", f"<title>{esc(t['title'])}</title>", s, count=1)
    for a in ('property="og:title"', 'name="twitter:title"'): s = re.sub(rf'<meta {a} content="[^"]*">', f'<meta {a} content="{html.escape(t["title"])}">', s)
    for a in ('name="description"', 'property="og:description"', 'name="twitter:description"'): s = re.sub(rf'<meta {a} content="[^"]*">', f'<meta {a} content="{html.escape(t["desc"])}">', s)
    s = re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>\n?', "", s)
    if faq_keys: s = once(s, "</head>", f'<script type="application/ld+json">{json.dumps(faq_ld(lang, *faq_keys), ensure_ascii=False)}</script>\n</head>')
    s = re.sub(r"<style>[\s\S]*?</style>\n?", "", s)
    a, b = s.index('<header class="bar"'), s.index("</footer>") + 9
    tail = re.sub(r"<script>\(function\(\)\{\nvar h=document\.documentElement[\s\S]*?</script>", "", s[b:], count=1)
    s = s[:a] + header(lang, alt) + f'<main class="s-main">{body}</main>' + footer(lang, alt) + PRICE_JS + tail
    write(path + "index.html", prices_fix(add_css(head_common(s))))

GUIDES = {l: f'<nav class="s-in s-guides" aria-label="{n}"><h2>{n}</h2>' + "".join(f'<a href="{h}">{x}</a>' for h, x in links) + "</nav>" for l, n, links in (
    ("en", "Guides", [("/respond-to-google-reviews/", "How to respond to Google reviews"), ("/respond-to-negative-google-reviews/", "How to respond to negative reviews"), ("/google-business-profile-optimisation-checklist/", "Google Business Profile checklist"), ("/add-business-to-google-maps/", "Add your business to Google Maps")]),
    ("es", "Guías", [("/es/responder-resenas-google/", "Cómo responder reseñas de Google"), ("/es/responder-resenas-negativas-google/", "Qué hacer con una reseña negativa"), ("/es/optimizar-perfil-de-empresa-google/", "Cómo optimizar tu perfil de empresa"), ("/es/registrar-negocio-google-maps/", "Registrar tu negocio en Google Maps")]))}
def build_main():
    for lang in LANGS:
        t = T[lang]; h = t["home"]; q = ("install", "tone", "after", "who")
        main_page("home", lang, f'<div class="s-in s-top"><div class="s-lead"><h1>{h["h1"]}</h1><p class="s-sub">{h["sub"]}</p><ul class="s-pills">{"".join(f"<li>{x}</li>" for x in h["ticks"])}</ul></div>{choices(lang, "home_cta")}</div>'
            f'<div class="s-in s-band">{band(lang)}</div>'
            f'<section class="s-demo"><div class="s-in s-two"><div class="s-lead"><h2>{h["h2"]}</h2><p class="s-sub">{h["p"]}</p></div>{chat(lang, "review", "post", "booking")}</div></section>{get(lang, "home", end=False)}{faq(lang, *q)}', *q)
        for key, parts, qs in (("google", ("review", "low"), ("low", "limit", "after", "noprofile", "who")), ("instagram", ("comment", "post"), ("igtype", "neg", "own", "after", "who"))):
            p = t[key]
            main_page(key, lang, f'<div class="s-in s-top"><div class="s-lead"><h1>{p["h1"]}</h1><p class="s-sub">{p["sub"]}</p>{button(lang, key, key + "_page", "hero")}{help_line(lang, key + "_page")}</div>{chat(lang, *parts, where="instagram")}</div>{get(lang, key)}{faq(lang, *qs)}{GUIDES.get(lang, "") if key == "google" else ""}', *qs)
        p = t["pricing"]; qs = ("twice", "contract", "tax", "change", "after")
        main_page("pricing", lang, f'<div class="s-in s-top"><div class="s-lead"><h1>{p["h1"]}</h1><p class="s-sub">{p["sub"]}</p></div>{choices(lang, "pricing_page")}</div>'
            f'<section><div class="s-in"><h2>{p["h2"]}</h2><div class="s-three">' + "".join(f'<div><h3 class="s-name">{m}{n}</h3>{ticks(i)}</div>' for n, m, i in p["inc"]) + f"</div></div></section>{faq(lang, *qs)}", *qs)
        p = t["how"]; qs = ("install", "tone", "after", "who")
        main_page("how", lang, f'<div class="s-in s-top"><div class="s-lead"><h1>{p["h1"]}</h1><p class="s-sub">{p["sub"]}</p></div><ol class="s-steps">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in p["steps"])
            + f'</ol></div><section><div class="s-in"><h2>{p["h2"]}</h2><div class="s-three s-pair">' + "".join(f"<div><h3>{n}</h3>{ticks(i)}</div>" for n, i in p["lists"])
            + f'</div></div></section><section><div class="s-in s-narrow">{choices(lang, "how_page")}</div></section>{faq(lang, *qs)}', *qs)
        p = t["about"]
        main_page("about", lang, f'<div class="s-in s-text"><h1>{p["h1"]}</h1>' + "".join(f"<h2>{a}</h2><p>{b}</p>" for a, b in p["body"]) + "</div>")
        p = t["why"]
        stat = lambda n, x, src, u: f'<li><strong>{n}</strong><p>{x}</p><a href="{u}" rel="noopener" target="_blank">{src}</a></li>'
        main_page("why", lang, f'<div class="s-in s-intro"><h1>{p["h1"]}</h1><p class="s-sub">{p["sub"]}</p></div>'
            + "".join(f'<section class="s-tight"><div class="s-in"><h2>{g}</h2><ul class="s-stats">{"".join(stat(*i) for i in items)}</ul></div></section>' for g, items in p["groups"])
            + f'<section><div class="s-in s-narrow">{choices(lang, "why_page")}<p class="s-small s-note">{p["note"]}</p></div></section>')

HELP = {"uk/claim-business/": "en", "mx/reclamar-negocio/": "es", "mx/crear-perfil-google/": "es", "mx/agregar-administrador/": "es"}
def build_help():  # step-by-step pages the app and WhatsApp link to: same content, the simple look
    for path, lang in HELP.items():
        s = old(path + "index.html")
        s = re.sub(r"body\.guide\{[^}]*\}", "", s)
        s = re.sub(r'<header class="bar">[\s\S]*?</header>', lambda m: header(lang), s, count=1)
        for a, b in (("BabyRock · Rosalia is an AI assistant", "BabyRock · Rosalia is your AI assistant on WhatsApp"), ("BabyRock · Rosalia es una asistente con IA", "BabyRock · Rosalia es tu asistente de IA en WhatsApp")): s = s.replace(a, b)
        assert 's-head' in s; write(path + "index.html", add_css(s))
    f = footer("en", "/es/").replace('<button type="button" data-br-ga-consent-open>' + T["en"]["cookies"] + "</button>", "")
    write("404.html", '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>Page not found | BabyRock</title>\n<meta name="robots" content="noindex,follow">\n<link rel="stylesheet" href="/css/simple.css?v=20261216b">\n</head>\n<body class="s">'
        + header("en") + '<main class="s-main"><div class="s-in s-intro"><h1>This page doesn’t exist</h1><p class="s-sub"><a href="/">Go to the homepage</a> · <a href="/es/" lang="es">Ir a la página de inicio</a></p></div></main>' + f + "</body>\n</html>\n")

def build_sitemap():
    s = old("sitemap.xml")
    for after, new in (("https://www.babyrock.ai/how-it-works/", "why"),):
        m = re.search(r"\s*<url>(?:(?!</url>)[\s\S])*?<loc>" + re.escape(after) + r"</loc>[\s\S]*?</url>", s); assert m
        block = m[0]; both = ""
        for i in (0, 1):
            b = block.replace(after, "https://www.babyrock.ai/" + PAGES[new][i]) if i == 0 else None
            if b is None: b = re.sub(r"<loc>.*?</loc>", f"<loc>https://www.babyrock.ai/{PAGES[new][1]}</loc>", both, count=1)
            b = b.replace("https://www.babyrock.ai/es/como-funciona/", "https://www.babyrock.ai/" + PAGES[new][1]); both += b
        s = s.replace(block, block + both, 1)
    fr = "".join(f"<url><loc>https://www.babyrock.ai/{P(k, 'fr')}</loc><lastmod>2026-12-14</lastmod></url>\n" for k in ("home", "google", "instagram", "pricing", "how", "why", "about"))
    s = once(s, "</urlset>", fr + "</urlset>")
    write("sitemap.xml", s)

def offer(lang, choice, campaign, content, spot):
    t = T[lang]["guide"]
    return f'<aside class="s-box" data-offer="{spot}"><h2>{t["h"]}</h2><p>{t["p"]}</p>{button(lang, choice, campaign, content, f"{content}-{spot}", source="organic", medium="seo")}</aside>'
WE = [  # Ben, 12 Dec 2026: the subject is "we" or "BabyRock", never "she"
    ("We're the team behind your AI assistant, Rosalia, who looks after your Google profile and Instagram from WhatsApp.", "We look after your Google profile and Instagram. You talk to us on WhatsApp through Rosalia, your AI assistant."),
    ("Somos el equipo detrás de tu asistente de IA, Rosalia, que cuida tu perfil de Google y tu Instagram desde WhatsApp.", "Cuidamos tu perfil de Google y tu Instagram. Hablas con nosotros por WhatsApp a través de Rosalia, tu asistente de IA."),
    ("Rosalia also suggests what to post around special dates, and replies to your reviews in your style.", "We also suggest what to post around special dates, and reply to your reviews in your style."),
    ("Rosalia, the assistant, suggests what to post each week and on special dates, and prepares photos", "We suggest what to post each week and on special dates, and prepare photos"),
    ("on special dates, and BabyRock prepares photos", "on special dates, and prepare photos"),
    ("Prepares photos from your own pictures; Rosalia suggests", "Prepares photos from your own pictures and suggests"),
    (", and Rosalia suggests", ", and suggests"), ("Rosalia suggests", "We suggest"),
    ("Además, Rosalia te sugiere qué publicar en fechas especiales y contesta tus reseñas", "Además, te sugerimos qué publicar en fechas especiales y contestamos tus reseñas"),
    ("Rosalia, la asistente, te sugiere qué publicar cada semana y en fechas especiales, y prepara fotos", "Te sugerimos qué publicar cada semana y en fechas especiales, y preparamos fotos"),
    ("Rosalia te sugiere qué publicar cada semana y en fechas especiales, y BabyRock prepara fotos", "Te sugerimos qué publicar cada semana y en fechas especiales, y preparamos fotos"),
    ("Prepara fotos a partir de las tuyas; Rosalia te sugiere", "Prepara fotos a partir de las tuyas y te sugiere"),
    (", y Rosalia te sugiere", ", y te sugiere"), ("Rosalia te sugiere", "Te sugerimos"),
    ("Tu asistente de IA, Rosalia, responde a tu estilo", "Respondemos a tu estilo"),
]
def build_text_pages():
    """Guides, comparisons, tools and legal pages keep their text and get the new header, footer, box and colours."""
    locs = [l.strip("/") for l in re.findall(r"<loc>https?://[^/]+(/[^<]*)", old("sitemap.xml"))]
    main = {p.strip("/") for pair in PAGES.values() for p in pair if p is not None} - {"respond-to-google-reviews", "es/blog"}
    for l in locs:
        if l in main or l == "investors/demos": continue
        f = l + "/index.html"; s = old(f); lang = "es" if l.startswith("es") else "en"
        own = re.search(r'utm_campaign=([\w-]+)&amp;utm_content=([\w-]+)', s[s.index("<main"):])
        camp, cont = own.groups() if own else ("page", l.split("/")[-1])
        alt = re.search(r'<a href="([^"]+)" hreflang="(?:es|en)"', s); alt = alt[1] if alt else ("/" if lang == "es" else "/es/")
        seen = []
        def box(m):
            seen.append(m[1]); return "" if m[1] == "mid" else offer(lang, "google", camp, cont, m[1])
        s = re.sub(r'<aside class="g-call g-offer" data-offer="([\w-]+)">[\s\S]*?</aside>', box, s)
        s = re.sub(r'<div class="g-sticky">[\s\S]*?</div>', "", s)
        s = re.sub(r'<div class="wrap g-cta">(?:(?!</div>)[\s\S])*?mini/signup[\s\S]*?</div>', lambda m: f'<div class="wrap">{offer(lang, "google", camp, cont, "end")}</div>', s)
        for a, b in WE: s = s.replace(a, b)
        s = re.sub(r"mini/signup\?(?!choice=)", "mini/signup?choice=google&amp;", s)
        body = s.index("<body"); s = s[:body] + re.sub(r"£17(?=/month| a month)", price("google", "en"), s[body:])
        s = re.sub(r'<header class="bar">[\s\S]*?</header>', header(lang), s, count=1)
        s = re.sub(r'<footer class="foot">[\s\S]*?</footer>', lambda m: footer(lang, alt) + PRICE_JS, s, count=1)
        s = s.replace("<main>", '<main class="s-old">', 1)
        write(f, prices_fix(add_css(head_common(s))))

if __name__ == "__main__":
    build_main(); build_text_pages(); build_help(); build_sitemap()
