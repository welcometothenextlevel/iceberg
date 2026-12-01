#!/usr/bin/env python3
"""Generates docs/ for the Iceberg Sàrl site. Run: python3 _build/build.py"""
import json, pathlib, html
from urllib.parse import quote
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs"
V = "24"                                  # bump to bust the CSS/JS cache
BASE = "https://welcometothenextlevel.github.io/iceberg/"
NOINDEX = True                            # False once live on iceberg-sarl.ch

TEL, TEL_D = "+41216261111", "021 626 11 11"
URG, URG_D = "+41797261111", "079 726 11 11"
WA = "41797261111"                        # TODO-CONFIRM WhatsApp on this mobile
MAIL = "info@iceberg-sarl.ch"
IG = "https://www.instagram.com/iceberg.sarl/"
AGENT = "agent_7501m8rvnvwge3pagtd5peqa3tr3"   # ElevenLabs text agent (NDL account), prompt = site facts
MAPS = "https://www.google.com/maps/search/?api=1&query=Chemin+du+Bois-de-Vaux+1%2C+1007+Lausanne"

P = {
 "phone": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2.2 2A17 17 0 0 1 3 5.2 2 2 0 0 1 5 3Z"/>',
 "arrow": '<path d="M4 12h15M13 6l6 6-6 6"/>', "close": '<path d="M6 6l12 12M18 6 6 18"/>',
 "left": '<path d="M15 5l-7 7 7 7"/>', "right": '<path d="m9 5 7 7-7 7"/>', "menu": '<path d="M3 7h18M3 12h18M3 17h18"/>',
 "play": '<path d="M8 5.5v13l11-6.5z" fill="currentColor"/>', "mail": '<path d="M3 6h18v12H3zM3 7l9 7 9-7"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/>', "send": '<path d="M5 12h13M12 5l7 7-7 7"/>',
 "ig": '<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17" cy="7" r=".8" fill="currentColor"/>',
}
def ic(n): return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{P[n]}</svg>'
WAI = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" stroke="none" d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3.1.8.8-3-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.3.3-.9.9-.9 2.2s.9 2.5 1.1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.7 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.2-.3-.2-.6-.4Z"/></svg>'
FLAKE = '<svg class="flake" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2v20M3.3 7l17.4 10M20.7 7 3.3 17M12 6 9.5 4M12 6l2.5-2M12 18l-2.5 2M12 18l2.5 2M5.6 8.3l-.8-3M5.6 8.3l-3 .8M18.4 15.7l.8 3M18.4 15.7l3-.8M18.4 8.3l.8-3M18.4 8.3l3 .8M5.6 15.7l-.8 3M5.6 15.7l-3-.8"/></svg>'
# the two facets of the logo mountain, reused as the only graphic device
FACETS = '<svg class="facets" viewBox="0 0 200 106" preserveAspectRatio="none" aria-hidden="true"><path class="f1" d="M59 0 110 42 37 106H0Z"/><path class="f2" d="M110 42 164 85 124.5 31 137 20 200 106H37Z"/></svg>'

def img(n, alt, w, h, cls="", lazy=True, extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<img src="assets/img/{n}.webp" alt="{html.escape(alt)}" width="{w}" height="{h}"{" loading=lazy" if lazy else ""} decoding="async"{c} {extra}>'
def ph(n, alt, w, h, cls="", lazy=True):
    return f'<figure class="ph {cls}">{img(n, alt, w, h, lazy=lazy)}<i class="veil"></i></figure>'
def wa(t): return f"https://wa.me/{WA}?text={quote(t)}"

NAV = [("climatisation.html","Climatisation"),("froid-commercial.html","Froid commercial"),("caves-a-vin.html","Caves à vin"),("locaux-techniques.html","Locaux techniques"),("depannage.html","Dépannage 24/24"),("index.html#realisations","Réalisations")]

def page(fn, title, desc, body, cls="", crumb=None):
    ld = [{"@context":"https://schema.org","@type":"HVACBusiness","@id":BASE+"#entreprise","name":"Iceberg Sàrl","slogan":"Coolers and heaters solutions","url":BASE,"telephone":TEL,"email":MAIL,
      "image":BASE+"assets/img/og.jpg","logo":BASE+"assets/img/logo.svg",
      "address":{"@type":"PostalAddress","streetAddress":"Chemin du Bois-de-Vaux 1","postalCode":"1007","addressLocality":"Lausanne","addressRegion":"VD","addressCountry":"CH"},
      "areaServed":["Lausanne","Suisse romande","Arc lémanique"],"sameAs":[IG],
      "openingHoursSpecification":[
        {"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday"],"opens":"07:30","closes":"12:00"},
        {"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday"],"opens":"13:30","closes":"18:00"},
        {"@type":"OpeningHoursSpecification","dayOfWeek":"Friday","opens":"07:30","closes":"12:00"},
        {"@type":"OpeningHoursSpecification","dayOfWeek":"Friday","opens":"13:30","closes":"16:30"}],
      "contactPoint":{"@type":"ContactPoint","telephone":URG,"contactType":"Dépannage 24h/24, 7j/7","availableLanguage":"fr"}}]
    if crumb:
        ld.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Accueil","item":BASE},{"@type":"ListItem","position":2,"name":crumb,"item":BASE+fn.replace(".html","")}]})
    home = fn == "index.html"
    nav = "".join(f'<a href="{u}"{" aria-current=page" if u==fn else ""}>{t}</a>' for u,t in NAV)
    offer = "#contact" if home else "index.html#contact"
    doc = f'''<!doctype html>
<html lang="fr-CH" class="no-js">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title><meta name="description" content="{html.escape(desc)}">
{'<meta name="robots" content="noindex">' if NOINDEX else ''}
<link rel="canonical" href="{BASE}{'' if home else fn.replace('.html','')}">
<meta property="og:type" content="website"><meta property="og:locale" content="fr_CH"><meta property="og:title" content="{title}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:image" content="{BASE}assets/img/og.jpg"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff"><link rel="icon" href="assets/img/mark.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/montserrat.woff2" as="font" type="font/woff2" crossorigin>
<script>document.documentElement.className='js'</script>
<link rel="stylesheet" href="assets/site.css?v={V}">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
</head>
<body class="{cls}">
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="top">
 <div class="top-in">
  <a class="brand" href="index.html" aria-label="Iceberg Sàrl, accueil"><img src="assets/img/logo-nav.svg" alt="Iceberg Sàrl" width="740" height="238"></a>
  <nav class="nav" aria-label="Navigation principale">{nav}</nav>
  <div class="top-cta">
   <a class="tel" href="tel:{TEL}">{ic('phone')}<span>{TEL_D}</span></a>
   <a class="btn" href="{offer}">Demander une offre</a>
   <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="menu">{ic('menu')}</button>
  </div>
 </div>
</header>
<div class="menu" id="menu" inert>
 <nav aria-label="Menu mobile">{nav}<a href="{offer}">Contact</a></nav>
 <div class="menu-b"><p>Dépannage 24h/24, 7j/7</p><a href="tel:{URG}">{URG_D}</a></div>
</div>
<main id="contenu">{body}</main>
<footer class="foot">
 <div class="wrap foot-in">
  <div class="foot-id"><img src="assets/img/logo-white.svg" alt="Iceberg Sàrl" width="740" height="324" loading="lazy"><p>Fiabilité, performance, durabilité.</p></div>
  <div><h2>Contact</h2><p>Chemin du Bois-de-Vaux 1<br>1007 Lausanne<br><a href="tel:{TEL}">{TEL_D}</a><br><a href="mailto:{MAIL}">{MAIL}</a></p></div>
  <div><h2>Horaires</h2><p>Lundi à jeudi<br>07h30–12h00, 13h30–18h00<br>Vendredi<br>07h30–12h00, 13h30–16h30</p></div>
  <div><h2>Dépannage 24h/24</h2><p><a class="foot-urg" href="tel:{URG}">{URG_D}</a><br>7 jours sur 7</p><a class="foot-ig" href="{IG}" target="_blank" rel="noopener">{ic('ig')}iceberg.sarl</a></div>
 </div>
 <div class="wrap foot-b"><span>© <span data-year>2026</span> Iceberg Sàrl</span><nav>{"".join(f'<a href="{u}">{t}</a>' for u,t in NAV[:5])}<a href="confidentialite.html">Protection des données</a></nav></div>
 {FACETS}
</footer>
<div class="bar"><a href="tel:{TEL}">{ic('phone')}Appeler</a><a href="{wa('Bonjour, ')}" target="_blank" rel="noopener">{WAI}WhatsApp</a><button type="button" class="ai-open">{ic('chat')}Question</button><a href="{offer}">{ic('mail')}Offre</a></div>
<div class="wa" id="wa">
 <div class="wa-box" role="dialog" aria-label="Écrire à Iceberg sur WhatsApp" inert>
  <div class="wa-h"><b>Iceberg Sàrl</b><span>Réponse par un technicien</span><button aria-label="Fermer">{ic('close')}</button></div>
  <div class="wa-b">
   <a target="_blank" rel="noopener" href="{wa('Bonjour, je souhaite signaler une panne : ')}">Signaler une panne</a>
   <a target="_blank" rel="noopener" href="{wa('Bonjour, je souhaite une offre pour une climatisation. Lieu : ')}">Offre climatisation</a>
   <a target="_blank" rel="noopener" href="{wa('Bonjour, je souhaite une offre pour une chambre froide. Lieu : ')}">Offre froid commercial</a>
   <a target="_blank" rel="noopener" href="{wa('Bonjour, j’ai un projet de cave à vin. Lieu : ')}">Projet de cave à vin</a>
   <a target="_blank" rel="noopener" href="{wa('Bonjour, ')}">Autre demande</a>
  </div>
 </div>
 <button type="button" class="ai-open ai-fab" aria-controls="ai" aria-expanded="false">{ic('chat')}Une question ?</button>
 <button class="wa-fab" aria-label="Contacter Iceberg sur WhatsApp" aria-expanded="false">{WAI}</button>
</div>
<section class="ai" id="ai" role="dialog" aria-label="Assistant Iceberg" data-agent="{AGENT}" data-offer="{offer}" inert>
 <div class="ai-h"><b>Une question ?</b><span>Assistant automatique, à partir des informations de ce site</span><button type="button" class="ai-x" aria-label="Fermer">{ic('close')}</button></div>
 <div class="ai-log" aria-live="polite">
  <p class="ai-m ai-a">Bonjour. Je réponds aux questions générales sur nos prestations, nos horaires et le déroulement d’un projet. Pour un prix, une offre est établie après étude du lieu.</p>
  <div class="ai-sg"><button type="button">Réalisez-vous des caves à vin ?</button><button type="button">Ma climatisation est en panne</button><button type="button">Quels sont vos horaires ?</button><button type="button">Comment obtenir une offre ?</button></div>
 </div>
 <form class="ai-f" autocomplete="off"><label class="sr" for="ai-q">Votre question</label><textarea id="ai-q" rows="1" maxlength="500" placeholder="Votre question" enterkeyhint="send"></textarea><button type="submit" aria-label="Envoyer">{ic('send')}</button></form>
 <p class="ai-u">Urgence 24h/24 : <a href="tel:{URG}">{URG_D}</a></p>
</section>
<script src="assets/vendor/gsap.min.js" defer></script><script src="assets/vendor/ScrollTrigger.min.js" defer></script><script src="assets/site.js?v={V}" defer></script><script src="assets/ai.js?v={V}" defer></script>
</body></html>'''
    (OUT/fn).write_text(doc, encoding="utf-8")

# --------------------------------------------------------------------- blocks
BRANDS = ["daikin","mitsubishi","panasonic","fujitsu","toshiba","hitachi","lg","samsung","haier","aermec","airwell","danfoss","siemens","sanyo","delonghi","whirlpool"]
from PIL import Image
def brands():
    o = ""
    for b in BRANDS:
        w, h = Image.open(OUT/f"assets/img/m-{b}.webp").size
        o += f'<li><img src="assets/img/m-{b}.webp" alt="{"LG" if b=="lg" else b.capitalize()}" width="{w}" height="{h}" loading="lazy"></li>'
    return f'''<section class="sec brands"><div class="wrap"><div class="head" data-r><h2>Les marques que nous installons</h2><p>Nous sommes à même de vous fournir les appareils des meilleures marques et d’en assurer l’entretien.</p></div><ul>{o}</ul></div></section>'''

def urgent():
    return f'''<section class="urg"><div class="wrap urg-in">
 <div data-r><h2>{FLAKE}Dépannage 24h/24, 7 jours sur 7</h2><p>Climatisation à l’arrêt, chambre froide qui remonte en température, cave ou local technique hors plage : un technicien Iceberg vous répond à toute heure en cas de problème urgent.</p></div>
 <div class="urg-n" data-r><a href="tel:{URG}">{URG_D}</a><div class="row"><a class="btn btn-w" href="tel:{URG}">{ic('phone')}Appeler le dépannage</a><a class="btn btn-ol" href="{wa('Bonjour, je souhaite signaler une panne : ')}" target="_blank" rel="noopener">{WAI}Envoyer une photo</a></div></div>
</div>{FACETS}</section>'''

def contact(default=""):
    opts = "".join(f'<option{" selected" if o==default else ""}>{o}</option>' for o in ["Climatisation ou pompe à chaleur","Froid commercial","Chambre de congélation","Cave à vin ou carnotzet","Local technique ou informatique","Réparation ou dépannage","Entretien","Autre"])
    return f'''<section class="sec contact" id="contact"><div class="wrap contact-in">
 <div class="contact-l" data-r><h2>Demander une offre</h2><p>Chaque projet fait l’objet d’une offre personnalisée, établie selon les exigences thermiques du lieu. Décrivez votre besoin, nous vous rappelons.</p>
  <dl><div><dt>Téléphone</dt><dd><a href="tel:{TEL}">{TEL_D}</a></dd></div><div><dt>Dépannage</dt><dd><a href="tel:{URG}">{URG_D}</a>, 24h/24</dd></div><div><dt>E-mail</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div><div><dt>Adresse</dt><dd>Chemin du Bois-de-Vaux 1, 1007 Lausanne<br><a class="lnk" href="{MAPS}" target="_blank" rel="noopener">Itinéraire{ic('arrow')}</a></dd></div><div><dt>Horaires</dt><dd>Lun–jeu 07h30–12h00, 13h30–18h00<br>Ven 07h30–12h00, 13h30–16h30<br><span class="st" data-status></span></dd></div></dl></div>
 <form class="form" id="form" novalidate>
  <div class="g2"><label>Nom<input name="Nom" autocomplete="name" required></label><label>Téléphone<input name="Téléphone" type="tel" inputmode="tel" autocomplete="tel" required></label></div>
  <div class="g2"><label>E-mail <em>(facultatif)</em><input name="E-mail" type="email" autocomplete="email"></label><label>NPA et localité<input name="Localité" autocomplete="address-level2" required></label></div>
  <label>Prestation<select name="Prestation">{opts}</select></label>
  <label>Votre message<textarea name="Message" rows="5" placeholder="Type de lieu, surfaces, appareil existant, délai souhaité…"></textarea></label>
  <p class="err" role="alert" hidden></p>
  <div class="row"><button type="button" class="btn" data-send="mail">{ic('mail')}Envoyer par e-mail</button><button type="button" class="btn btn-ol2" data-send="wa">{WAI}Envoyer sur WhatsApp</button></div>
  <p class="fine">Le message s’ouvre dans votre messagerie, prêt à envoyer. Aucune donnée n’est enregistrée sur ce site.</p>
 </form>
</div></section>'''

def faq(items):
    return '<section class="sec faq"><div class="wrap faq-in"><h2 data-r>Questions fréquentes</h2><div>' + "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in items) + '</div></div></section>'

# --------------------------------------------------------------------- réalisations
WORKS = [
 dict(k="cave26", t="Cave à vin sur mesure", y="2026", s="Conception et intégration du froid, agencement bois et éclairage.", cover=("cave-22_5",900,1600), m=["video:reel-cave:cave-13_2","cave-9_2","cave-13_2","cave-15","cave-21","cave-5_3","cave-11","cave-4_3","cave-22_5"], ig="De-K2QBMTwr", cap="L’art du froid au service du sur-mesure : une cave à vin où esthétique, précision et performance frigorifique se rencontrent. Film : @thefresh.ch"),
 dict(k="clim19", t="Climatisation d’un appartement", y="2019", s="Deux unités extérieures en terrasse, unités murales et consoles intérieures.", cover=("ig-clim-1",1080,1076), m=[f"ig-clim-{i}" for i in (1,3,5,2,4,10,6,7,8,9)], ig="BzX37SVoMIy", cap="Installation de climatisation réversible : unités extérieures en terrasse, goulottes assorties à la façade, unités murales et consoles."),
 dict(k="cave20", t="Cave à vin voûtée", y="2020", s="Cave vitrée sous voûte, rangements et éclairage intégrés.", cover=("ig-cave-2020",1060,982), m=["ig-cave-2020"], ig="CEg_3xNgMVJ", cap="Cave à vin sur mesure sous voûte, fermée par une paroi vitrée."),
 dict(k="mob20", t="Climatiseur mobile", y="2020", s="Solution sans travaux pour des bureaux, unité extérieure déconnectable.", cover=("ig-mobile-1",1080,1079), m=["ig-mobile-1","ig-mobile-2"], ig="CElkHErAuE1", cap="Climatiseur mobile installé dans des bureaux à Crissier, avec son unité extérieure."),
]
def works(keys=None, h="Réalisations", intro=True):
    ws = [w for w in WORKS if not keys or w["k"] in keys]
    def cnt(w):
        n=len([x for x in w["m"] if not x.startswith("video")]); s=f'{n} photo{"s" if n>1 else ""}'
        return s+(" et un film" if any(x.startswith("video") for x in w["m"]) else "")
    cards = "".join(f'<a class="work" href="https://www.instagram.com/p/{w["ig"]}/" data-work="{WORKS.index(w)}" aria-label="{w["t"]}, {w["y"]} : voir les photos">{ph(w["cover"][0], w["t"], *w["cover"][1:])}<span class="work-t"><b>{w["t"]}</b><span>{w["y"]}</span></span><span class="work-s">{w["s"]}</span><span class="work-n">{cnt(w)}</span></a>' for w in ws)
    return f'''<section class="sec works" id="realisations"><div class="wrap"><div class="head" data-r><h2>{h}</h2>{'<p>Une sélection de chantiers publiés sur notre compte Instagram.</p>' if intro else ''}<a class="lnk" href="{IG}" target="_blank" rel="noopener">{ic('ig')}Suivre iceberg.sarl</a></div><div class="works-g n{len(ws)}">{cards}</div></div></section>'''
LIGHTBOX = f'<dialog class="lb" aria-label="Réalisation"><div class="lb-m"></div><button class="lb-n lb-p" aria-label="Précédente">{ic("left")}</button><button class="lb-n lb-x2" aria-label="Suivante">{ic("right")}</button><div class="lb-t"><p class="lb-h"></p><p class="lb-c"></p><p class="lb-i"></p><a class="lnk lb-l" target="_blank" rel="noopener">Voir la publication{ic("arrow")}</a></div><button class="lb-x" aria-label="Fermer">{ic("close")}</button></dialog><script type="application/json" id="works">' + json.dumps([{k: w[k] for k in ("t","y","m","ig","cap")} for w in WORKS], ensure_ascii=False) + '</script>'

# --------------------------------------------------------------------- home
DOMAINS = [
 ("climatisation.html","Climatisation et pompe à chaleur","Climatiseurs split, multisplit, mobiles et réversibles pour logements, bureaux et commerces. Un même appareil rafraîchit l’été et chauffe l’hiver."),
 ("froid-commercial.html","Froid commercial","Chambres froides, chambres de congélation, garde-mangers et frigos professionnels pour la restauration, l’hôtellerie et le commerce."),
 ("caves-a-vin.html","Caves à vin et carnotzets","Projets et réalisations sur mesure : température et hygrométrie stables, groupe de froid intégré à l’agencement."),
 ("locaux-techniques.html","Locaux techniques et informatiques","Refroidissement de salles serveurs, bureaux et centrales de téléphonie, en combinant freecooling et froid mécanique."),
]
def home():
    dom = "".join(f'<li data-r><a href="{u}"><h3>{t}</h3><p>{d}</p><span class="go">{ic("arrow")}</span></a></li>' for u,t,d in DOMAINS)
    return f'''
<section class="hero"><div class="wrap hero-in">
 <div class="hero-t">
  <h1>Climatisation, froid commercial et caves à vin sur&nbsp;mesure</h1>
  <p>Iceberg Sàrl vend, installe, répare et entretient vos installations de climatisation et de froid à Lausanne, en Suisse romande et sur l’arc lémanique.</p>
  <div class="row"><a class="btn" href="#contact">Demander une offre</a><a class="btn btn-ol2" href="tel:{TEL}">{ic('phone')}{TEL_D}</a></div>
  <p class="hero-u">{FLAKE}Dépannage 24h/24, 7j/7 : <a href="tel:{URG}">{URG_D}</a></p>
 </div>
 <div class="hero-m">{FACETS}<figure class="ph hero-v"><video autoplay muted loop playsinline preload="auto" poster="assets/img/cave-3.webp" src="assets/video/cave.mp4" aria-label="Film d’une cave à vin réalisée par Iceberg"></video><i class="veil"></i><figcaption>Cave à vin sur mesure, 2026</figcaption></figure></div>
</div></section>

<section class="sec svc"><div class="wrap"><div class="head" data-r><h2>Nos prestations</h2><p>Une seule équipe suit votre installation, du choix de l’appareil à son entretien.</p></div>
 <div class="svc-g">
  <article data-r><h3>Vente</h3><p>Nous vous fournissons les appareils des meilleures marques, choisis selon le lieu et l’usage.</p></article>
  <article data-r><h3>Installation</h3><p>Notre savoir-faire nous permet de garantir une intervention rapide et un travail de haute qualité.</p></article>
  <article data-r><h3>Réparation et SAV</h3><p>Experts en diagnostic, nous remettons en marche tout type d’installation, y compris la vôtre.</p></article>
  <article data-r><h3>Dépannage 24/24</h3><p>Un service à votre écoute jour et nuit, 7 jours sur 7, en cas de problème urgent.</p></article>
 </div></div></section>

<section class="sec dom"><div class="wrap dom-in"><div class="head" data-r><h2>Domaines d’intervention</h2></div><ul class="dom-l">{dom}</ul></div></section>

<section class="sec feat"><div class="wrap feat-in">
 <div class="feat-t" data-r><h2>Cave à vin sur mesure</h2><p>Une cave où l’esthétique, la précision et la performance frigorifique se rencontrent. Le groupe de froid est dimensionné pour la pièce et intégré à l’agencement : on voit le bois, la lumière et les bouteilles.</p>
  <dl><div><dt>Prestation</dt><dd>Étude, fourniture et installation du froid</dd></div><div><dt>Réalisation</dt><dd>2026</dd></div><div><dt>Film</dt><dd>The Fresh</dd></div></dl>
  <div class="row"><button class="btn" data-work="0">{ic('play')}Voir le film et les photos</button><a class="lnk" href="caves-a-vin.html">Caves à vin{ic('arrow')}</a></div></div>
 <div class="feat-g">{ph('cave-9_2','Allée centrale de la cave, étagères éclairées',900,1600,'f1')}{ph('cave-13_2','Verres suspendus et bouteilles mises en valeur',900,1600,'f2')}{ph('cave-21','Bouteilles rangées sur étagères en bois',900,1600,'f3')}</div>
</div></section>

{works(["clim19","cave20","mob20"],"Autres réalisations")}

<section class="sec know"><div class="wrap"><div class="head" data-r><h2>Savoir-faire</h2><p>Le climatiseur ne sert plus uniquement à refroidir l’air. Nous choisissons et réglons chaque installation pour le confort, la consommation et la qualité de l’air.</p></div>
 <div class="know-g">
  <article data-r><h3>Réversible</h3><p>Les climatiseurs actuels sont des pompes à chaleur : ils chauffent en hiver et rafraîchissent en été.</p></article>
  <article data-r><h3>Freecooling</h3><p>Pour les locaux informatiques et les centrales de téléphonie, l’association du freecooling et d’un froid mécanique de dernière génération permet d’économiser jusqu’à 70 % d’énergie électrique par rapport à un climatiseur conventionnel.</p>
   <div class="bars" role="img" aria-label="Consommation électrique : climatiseur conventionnel 100, freecooling et froid mécanique 30"><div><span>Climatiseur conventionnel</span><i style="--w:100%"></i><b>100</b></div><div><span>Freecooling et froid mécanique</span><i style="--w:30%"></i><b>30</b></div></div></article>
  <article data-r><h3>Qualité de l’air</h3><p>Filtres à charbon actif, filtres antibactériens, lampes UV et ionisation : l’air que vous respirez est plus propre et plus sain.</p></article>
 </div></div></section>

{urgent()}

<section class="sec about"><div class="wrap about-in">
 <div class="about-m">{ph('cave-3','Un technicien Iceberg ouvre la porte d’une cave à vin terminée',900,1600)}</div>
 <div class="about-t" data-r><h2>L’entreprise</h2><p>Iceberg Sàrl a son siège à Lausanne et intervient depuis plusieurs années en Suisse romande et sur l’arc lémanique.</p><p>Spécialisée dans le refroidissement de locaux informatiques, de bureaux et de centrales de téléphonie, l’entreprise réalise aussi des climatisations résidentielles, des chambres froides, des chambres de congélation, des garde-mangers, des carnotzets et des caves à vin sur mesure.</p>
  <ul class="vals"><li>Fiabilité</li><li>Performance</li><li>Durabilité</li></ul>
  <p class="refs">Parmi nos clients : la CGN, pour l’entretien, et le restaurant Leonardo.</p></div>
</div></section>
{brands()}
{faq([("Une climatisation peut-elle aussi chauffer ?","Oui. Les climatiseurs actuels sont réversibles : ce sont des pompes à chaleur qui chauffent en hiver et rafraîchissent en été."),("Intervenez-vous sur une installation que vous n’avez pas posée ?","Oui. Nous diagnostiquons et réparons tout type d’installation."),("Existe-t-il une solution sans unité extérieure fixe ?","Oui : les climatiseurs mobiles et mobiles déconnectables conviennent aux locataires, aux bureaux ou à un besoin temporaire."),("Comment est établie l’offre ?","Chaque offre est personnalisée et tient compte des exigences thermiques du lieu : volume, exposition, usage et contraintes d’installation."),("Dans quelle région intervenez-vous ?","À Lausanne, en Suisse romande et sur l’arc lémanique.")])}
{contact()}
<section class="map"><iframe title="Iceberg Sàrl, Chemin du Bois-de-Vaux 1, Lausanne" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Chemin+du+Bois-de-Vaux+1,+1007+Lausanne&z=15&hl=fr&output=embed"></iframe></section>
{LIGHTBOX}'''

# --------------------------------------------------------------------- service pages
STEPS = [("Prise de contact","Vous décrivez le lieu et le besoin, par téléphone, WhatsApp ou e-mail."),("Visite et étude","Nous relevons les contraintes du lieu et dimensionnons l’installation."),("Offre personnalisée","Vous recevez une offre détaillée, matériel et main-d’œuvre."),("Installation et suivi","Mise en service, réglages, puis entretien et dépannage par la même équipe.")]
def service(fn, title, desc, crumb, h1, lead, media, items, gallery, qs, default, work_keys=None, steps=STEPS):
    it = "".join(f'<article data-r><h3>{a}</h3><p>{b}</p></article>' for a,b in items)
    st = "".join(f'<li data-r><b>{a}</b><span>{b}</span></li>' for a,b in steps)
    gal = ""
    if gallery:
        gal = f'<section class="sec gal"><div class="wrap"><div class="head" data-r><h2>{gallery[0]}</h2></div><div class="gal-g">' + "".join(ph(n,a,w,h) for n,a,w,h in gallery[1]) + '</div></div></section>'
    m = ph(*media, lazy=False) if media else f'<div class="hero-fac">{FACETS}</div>'
    body = f'''<section class="hero sub"><div class="wrap hero-in">
 <div class="hero-t"><nav class="bc" aria-label="Fil d’Ariane"><a href="index.html">Accueil</a><span>/</span>{crumb}</nav><h1>{h1}</h1><p>{lead}</p>
  <div class="row"><a class="btn" href="#contact">Demander une offre</a><a class="btn btn-ol2" href="tel:{URG if fn=='depannage.html' else TEL}">{ic('phone')}{URG_D if fn=='depannage.html' else TEL_D}</a></div></div>
 <div class="hero-m">{m}</div></div></section>
<section class="sec svc"><div class="wrap"><div class="head" data-r><h2>Ce que nous faisons</h2></div><div class="svc-g g3">{it}</div></div></section>
{gal}{works(work_keys,"Réalisations",False) if work_keys else ""}
<section class="sec steps"><div class="wrap steps-in"><div class="head" data-r><h2>Déroulement</h2></div><ol>{st}</ol></div></section>
{urgent() if fn!='depannage.html' else brands()}{faq(qs)}{contact(default)}{LIGHTBOX if work_keys else ""}'''
    page(fn, title, desc, body, "svc", crumb)

OUT.mkdir(exist_ok=True)
page("index.html","Iceberg Sàrl | Climatisation, froid commercial et caves à vin à Lausanne","Iceberg Sàrl, Lausanne : vente, installation, réparation et dépannage 24h/24 de climatisations, pompes à chaleur, chambres froides et caves à vin sur mesure.",home(),"home")
service("climatisation.html","Climatisation et pompe à chaleur à Lausanne | Iceberg Sàrl","Climatiseurs split, multisplit, mobiles et réversibles à Lausanne et en Suisse romande : vente, installation, entretien et réparation.","Climatisation","Climatisation et pompe à chaleur","Les climatiseurs actuels sont réversibles. Une seule installation rafraîchit l’été, chauffe l’hiver et filtre l’air de votre logement ou de vos bureaux.",("ig-clim-10","Unité murale installée au-dessus d’une porte",1080,1076),
 [("Split et multisplit","Une unité extérieure pour une ou plusieurs unités intérieures, murales ou en console, réglables pièce par pièce."),("Réversible","Le même appareil chauffe en hiver et rafraîchit en été."),("Mobile et déconnectable","Une solution sans travaux pour les locataires, les bureaux ou un besoin temporaire."),("Qualité de l’air","Filtres à charbon actif, antibactériens, lampes UV et ionisation."),("Réparation et SAV","Diagnostic et réparation de tout type d’installation, y compris celles que nous n’avons pas posées."),("Grandes marques","Daikin, Mitsubishi, Panasonic, Fujitsu, Toshiba, Hitachi, LG, Samsung et d’autres.")],
 None,[("Faut-il une autorisation pour poser une unité extérieure ?","Les règles dépendent de la commune et, en copropriété, du règlement de l’immeuble. Nous vérifions ce point avec vous avant l’installation."),("Quelle différence entre climatiseur et pompe à chaleur ?","Un climatiseur réversible est une pompe à chaleur air-air : il évacue la chaleur l’été et en apporte l’hiver."),("Installez-vous dans des bureaux et des commerces ?","Oui, en logement, bureaux, commerces et locaux techniques.")],"Climatisation ou pompe à chaleur",["clim19","mob20"])
service("froid-commercial.html","Froid commercial et chambres froides à Lausanne | Iceberg Sàrl","Chambres froides, chambres de congélation, garde-mangers et frigos professionnels à Lausanne et en Suisse romande : installation, entretien, dépannage 24h/24.","Froid commercial","Froid commercial","Chambres froides, chambres de congélation, garde-mangers et frigos professionnels pour la restauration, l’hôtellerie, le commerce et l’industrie.",None,
 [("Chambres froides","Dimensionnées selon vos volumes, vos produits et le rythme de vos livraisons."),("Chambres de congélation","Le froid négatif, prévu pour tenir même quand la porte s’ouvre souvent."),("Garde-mangers","Une pièce fraîche sur mesure, en cuisine professionnelle ou à domicile."),("Frigos professionnels","Entretien, réparation et installation de vos meubles et points de froid."),("Entretien","Un suivi régulier limite les pannes et la consommation."),("Dépannage 24h/24","Un stock n’attend pas les heures de bureau : nous répondons jour et nuit.")],
 None,[("Ma chambre froide remonte en température, que faire ?",f'Gardez la porte fermée et appelez le <a href="tel:{URG}">{URG_D}</a>, jour et nuit.'),("Réparez-vous toutes les marques ?","Nous diagnostiquons et réparons tout type d’installation."),("Proposez-vous un contrat d’entretien ?","Oui. Décrivez-nous vos équipements et nous vous ferons une offre adaptée.")],"Froid commercial")
service("caves-a-vin.html","Caves à vin et carnotzets sur mesure à Lausanne | Iceberg Sàrl","Caves à vin et carnotzets sur mesure à Lausanne et en Suisse romande : étude, froid, hygrométrie et intégration à l’agencement.","Caves à vin","Caves à vin et carnotzets sur mesure","Nous étudions le froid de votre cave ou de votre carnotzet et l’intégrons à l’agencement, du premier croquis à l’entretien.",("cave-9_2","Cave à vin sur mesure réalisée par Iceberg",900,1600),
 [("Température stable","Une cave se tient en général autour de 12 °C. Ce sont les variations qui abîment le vin."),("Hygrométrie maîtrisée","Une humidité suffisante préserve les bouchons et les étiquettes."),("Intégration","Le groupe de froid est placé et habillé pour rester discret dans l’agencement."),("Carnotzets","Un lieu où l’on conserve, mais aussi où l’on reçoit."),("Restaurants et hôtels","Des caves visibles en salle, qui font partie du décor."),("Entretien et dépannage","Nous suivons l’installation et répondons 24h/24.")],
 ("Photos de chantier",[("cave-13_2","Verres suspendus et bouteilles",900,1600),("cave-5_3","Bouteilles alignées sur étagères éclairées",900,1600),("cave-11","Étagères inclinées et éclairage intégré",900,1600)]),
 [("Peut-on transformer une pièce existante ?","Souvent oui. L’isolation, le volume et l’évacuation de la chaleur sont les premiers points que nous étudions."),("Le groupe de froid est-il bruyant ?","Le niveau sonore dépend du matériel et de son emplacement ; c’est un critère traité dès l’étude."),("Entretenez-vous des caves existantes ?","Oui, y compris celles que nous n’avons pas réalisées.")],"Cave à vin ou carnotzet",["cave26","cave20"])
service("locaux-techniques.html","Climatisation de locaux techniques et informatiques à Lausanne | Iceberg Sàrl","Refroidissement de salles serveurs, bureaux et centrales de téléphonie : freecooling et froid mécanique, jusqu’à 70 % d’électricité en moins.","Locaux techniques","Locaux techniques et informatiques","Refroidissement de salles serveurs, de bureaux et de centrales de téléphonie mobile et fixe, en Suisse romande.",None,
 [("Freecooling","Lorsque l’air extérieur est assez frais, il refroidit le local presque sans compresseur."),("Froid mécanique","Quand il fait trop chaud dehors, une machine de dernière génération prend le relais."),("Close control","Une régulation précise de la température pour des équipements sensibles."),("Jusqu’à 70 % d’économie","D’énergie électrique, par rapport à un climatiseur conventionnel."),("Téléphonie","Centrales mobiles et fixes, locaux techniques."),("Intervention 24h/24","Une salle qui chauffe se traite immédiatement.")],
 None,[("Le freecooling est-il adapté à la Suisse romande ?","Notre climat offre de nombreuses heures fraîches dans l’année. Le gain réel dépend du local et de sa charge thermique."),("Peut-on conserver l’installation existante ?","Nous commençons par un diagnostic et vous disons si elle peut être réparée ou optimisée."),("Intervenez-vous la nuit ?",f'Oui, au <a href="tel:{URG}">{URG_D}</a>.')],"Local technique ou informatique")
service("depannage.html","Dépannage climatisation et froid 24h/24 à Lausanne | Iceberg Sàrl","Dépannage 24h/24 et 7j/7 à Lausanne et en Suisse romande : climatisation, chambre froide, congélation, cave à vin, local technique.","Dépannage 24/24","Dépannage 24h/24, 7 jours sur 7","Climatisation, pompe à chaleur, chambre froide, congélation, cave à vin ou local technique : un technicien vous répond à toute heure.",("van-1","Le véhicule d’intervention Iceberg Sàrl",720,1280),
 [("Diagnostic","Experts en diagnostic, nous trouvons la cause de la panne sur tout type d’installation."),("Réparation","Climatiseurs, pompes à chaleur, groupes de froid et meubles frigorifiques."),("Toutes marques","Y compris une installation que nous n’avons pas posée.")],
 None,[("Le numéro fonctionne-t-il le week-end ?","Oui, 24 heures sur 24 et 7 jours sur 7."),("Puis-je envoyer une photo de la panne ?","Oui, par WhatsApp : la plaque signalétique et le code d’erreur nous aident à préparer l’intervention."),("Réparez-vous les frigos professionnels ?","Oui, nous entretenons, réparons et installons les frigos professionnels.")],"Réparation ou dépannage",None,
 [("Appelez",f'Le <a href="tel:{URG}">{URG_D}</a>, jour et nuit.'),("Décrivez","Le lieu, l’appareil et ce qui s’affiche. Une photo par WhatsApp fait gagner du temps."),("Préservez le froid","Gardez les portes fermées et limitez les ouvertures."),("Intervention","Diagnostic et remise en service dans les meilleurs délais.")])
page("confidentialite.html","Protection des données | Iceberg Sàrl","Protection des données du site Iceberg Sàrl.",f'''<section class="txt"><div class="wrap"><h1>Protection des données</h1><p>Responsable : Iceberg Sàrl, Chemin du Bois-de-Vaux 1, 1007 Lausanne, <a href="mailto:{MAIL}">{MAIL}</a>.</p><h2>Formulaire</h2><p>Le formulaire n’enregistre rien sur ce site. Il prépare un message que vous envoyez vous-même par e-mail ou par WhatsApp.</p><h2>Services tiers</h2><p>La carte provient de Google Maps, qui peut recevoir votre adresse IP lors de son affichage. Les liens WhatsApp et Instagram ouvrent des services de Meta.</p><h2>Cookies</h2><p>Ce site ne dépose pas de cookies de mesure d’audience.</p><h2>Vos droits</h2><p>Vous pouvez demander l’accès, la rectification ou la suppression de vos données en nous écrivant.</p></div></section>''',"svc")
page("404.html","Page introuvable | Iceberg Sàrl","Cette page n’existe pas.",f'''<section class="txt"><div class="wrap"><h1>Page introuvable</h1><p>Ce lien n’existe plus.</p><div class="row"><a class="btn" href="{BASE}">Retour à l’accueil</a><a class="btn btn-ol2" href="tel:{TEL}">{TEL_D}</a></div></div></section>''',"svc")
p = OUT/"404.html"; p.write_text(p.read_text().replace("<head>", f'<head><base href="{BASE}">', 1))
(OUT/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
(OUT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{BASE}{u}</loc></url>" for u in ["","climatisation","froid-commercial","caves-a-vin","locaux-techniques","depannage"]) + "</urlset>")
(OUT/".nojekyll").write_text("")
print("built")
