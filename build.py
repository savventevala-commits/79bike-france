# -*- coding: utf-8 -*-
"""Génère le site vitrine statique 79bike-france.com (FR)."""
import os, html, json

OUT = os.path.join(os.path.dirname(__file__), "dist")
ROD = "https://www.rideondistribution.com/fr"
CDN = "https://cdn.shopify.com/s/files/1/0981/5814/9979/files/"
SITE = "https://www.79bike-france.com"

M = [
 dict(slug="falcon-gt", name="Falcon GT L1e-B", fam="Falcon", tag="Homologuée route", handle="79bike-falcon-gt-16000w",
  pitch="Le modèle le plus puissant de la gamme : 16 800 W et 610 N·m en mode off-road, homologuée L1e-B pour la route.",
  usage="Route à 45 km/h (L1e-B). Mode off-road jusqu'à 95 km/h réservé aux terrains privés.",
  specs=[("Catégorie","L1e-B (cyclomoteur)"),("Moteur","16 800 W crête"),("Couple","610 N·m"),("Batterie","72 V / 40 Ah (≈ 2,9 kWh), IP67"),
         ("Charge","3 à 4 h"),("Vitesse","45 km/h route · 95 km/h off-road (terrain privé)"),("Autonomie","Jusqu'à 120 km selon usage"),
         ("Poids","69 kg batterie incluse"),("Hauteur de selle","820 mm"),("Freins","Disques 220 mm AV/AR"),
         ("Fourche","FastAce réglable (précharge, détente, compression)"),("Pneus","AV 70/100-19 · AR 90/90-18")],
  colors="Coloris selon disponibilité",
  imgs=["FalconGT_72V40AHElectricDirtBike_1600x_b4564126-83ca-4768-8396-b21e8c70681b.webp?v=1782599393",
        "22ea0211722a2d923b16beb32d4cad6_1_8e78dd2e-2f0e-499c-8c3d-8a4543614d18.png?v=1782599392"]),
 dict(slug="falcon-pro-off-road", name="Falcon Pro Off-Road", fam="Falcon", tag="Tout-terrain", handle="falcon-pro-offroad",
  pitch="La référence légère pour le motocross loisir et l'enduro : 59 kg, 72 V et 10 000 W pour progresser et se faire plaisir.",
  usage="Terrain privé et circuit uniquement (non homologuée route).",
  specs=[("Moteur","10 000 W crête"),("Couple","410 N·m à la roue (annoncé)"),("Batterie","72 V / 35 Ah, cellules LG M50LT, IP67"),
         ("Autonomie","Jusqu'à 120 km en mode Eco"),("Poids","59 kg"),("Suspensions","Fourche inversée réglable, amortisseur réglable"),
         ("Freins","Hydrauliques 4 pistons"),("Cadre","Aluminium forgé"),("Pneus","Maxxis cross"),("Homologation","Non — usage terrain privé")],
  colors="Noir/Gris, Noir/Factory, Noir/Rouge, Noir/Jaune, Noir/Violet, Argent/Violet, Argent/Rouge, Argent/Jaune",
  imgs=["image6_163aa8c3-3466-4073-a26e-1d3deb80be9c.jpg?v=1782599376","image17_5f7a1c9f-5254-489c-8118-100520748408.jpg?v=1782599376",
        "image16_db9d533c-7898-4e81-9975-2774995f1bcb.jpg?v=1782599377","image7_f6245563-8422-42c2-8b60-2d858cc33a49.jpg?v=1782599377"]),
 dict(slug="falcon-pro-l1e-b", name="Falcon Pro L1e-B", fam="Falcon", tag="Homologuée route", handle="79bike-falcon-pro-homologuee-l1eb",
  pitch="Une seule moto pour la route et le terrain : homologuée L1e-B, permis AM dès 14 ans, et un mode off-road 10 kW pour le terrain privé.",
  usage="Route à 45 km/h (L1e-B, permis AM). Mode off-road réservé aux terrains privés.",
  specs=[("Catégorie","L1e-B (cyclomoteur, équivalent 50 cm³)"),("Vitesse route","45 km/h"),("Mode off-road (terrain privé)","10 000 W crête · 410 N·m"),
         ("Batterie","72 V / 35 Ah (≈ 2,5 kWh), IP67"),("Poids","59 kg"),("Freins","Hydrauliques 4 pistons AV/AR"),
         ("Suspensions","Fourche inversée réglable"),("Cadre","Aluminium"),("Permis","AM (ex-BSR) dès 14 ans")],
  colors="Noir/Rouge, Noir/Jaune, Noir/Violet, Argent/Violet",
  imgs=["https://79bike.com/cdn/shop/files/DSC00124.jpg?v=1729247187&width=1600","https://79bike.com/cdn/shop/files/DSC00023.jpg?v=1729247187&width=1200","https://79bike.com/cdn/shop/files/DSC00047.jpg?v=1729247187&width=1200","https://79bike.com/cdn/shop/files/DSC00165.jpg?v=1729247187&width=1200"]),
 dict(slug="falcon-lite", name="Falcon Lite", fam="Falcon", tag="Tout-terrain", handle="79bike-falcon-lite",
  pitch="Le point d'entrée de la gamme Falcon : 63 kg, 8 000 W et trois modes de puissance pour débuter et progresser en tout-terrain.",
  usage="Terrain privé, circuit ou espace autorisé (non homologuée route).",
  specs=[("Moteur","Central (mid-drive), 8 000 W crête"),("Couple","340 N·m"),("Vitesse max","Jusqu'à 85 km/h"),
         ("Batterie","72 V / 30 Ah NMC, cellules M50LT"),("Autonomie","Jusqu'à 80 km"),("Charge","3 à 4 h"),("Modes","E, D, S"),
         ("Poids","63 kg batterie incluse"),("Suspensions","AV 200 mm réglable · AR 85 mm"),("Freins","Disques 220 / 203 mm"),
         ("Pneus","AV 70/100-19 · AR 3.0-18"),("Hauteur de selle","830 mm")],
  colors="Noir",
  imgs=["DSC00025.png?v=1790153703","2_c00da87c-38d6-458c-ac03-5a660a017a03.png?v=1790154669","DSC00024.png?v=1790153703","DSC00027.png?v=1790153703"]),
 dict(slug="lynx", name="Lynx Off-Road", fam="Lynx", tag="Tout-terrain", handle=None,
  pitch="Moteur central 12 000 W, 410 N·m et 120 km d'autonomie pour 66 kg : un excellent rapport performance/poids pour l'enduro et le cross.",
  usage="Terrain privé et circuit (non homologuée route). Riders de 18 ans et plus.",
  specs=[("Moteur","Central (mid-drive), 12 000 W crête"),("Couple","410 N·m"),("Vitesse max","90 km/h"),
         ("Batterie","72 V / 40 Ah, cellules LG"),("Autonomie","Jusqu'à 120 km"),("Charge","4 h"),("Poids","66 kg batterie incluse"),
         ("Cadre","Aluminium 6061 T4/T6"),("Suspensions","Fourche FastAce 200 mm · amortisseur 200 mm"),
         ("Freins","Hydrauliques, disques 220 mm"),("Pneus","AV 80/100-19 · AR 3.0-18"),("Bonus","Enceinte Bluetooth intégrée")],
  colors="Noir/Or, Noir/Violet, Noir/Jaune",
  imgs=["90_29579e8d-2a7f-40dc-b75b-d2f9939713c0.png?v=1783956067","45_c80baa5b-be08-4451-b006-b5239798dea4.png?v=1783956065",
        "90_2760045e-795b-404a-8e17-00d331504f61.png?v=1783956066","90_b497bea1-7c3e-4f51-92f5-8af9048aecb1.png?v=1794998020"]),
 dict(slug="lynx-l1e-b", name="Lynx L1e-B", fam="Lynx", tag="Homologuée route", handle="79bike-lynx-l1e-b-homologuee",
  pitch="La Lynx homologuée : permis AM dès 14 ans, équipement route de série, et 12 000 W en mode terrain sur espace privé.",
  usage="Route à 45 km/h (L1e-B, permis AM). Mode terrain réservé aux espaces privés.",
  specs=[("Catégorie","L1e-B (cyclomoteur)"),("Vitesse","45 km/h route · jusqu'à 90 km/h en mode terrain (privé)"),
         ("Moteur","Central, 12 000 W crête en mode terrain"),("Couple","410 N·m"),("Batterie","72 V / 40 Ah, cellules LG"),
         ("Autonomie","Jusqu'à 120 km"),("Charge","Environ 4 h"),("Poids","66 kg batterie incluse"),("Hauteur de selle","855 mm"),
         ("Suspensions","Fourche FastAce 203 mm · amortisseur 85 mm"),("Freins","Disques 220 mm AV/AR"),
         ("Équipement route","Phare LED homologué, clignotants, rétroviseurs, support de plaque")],
  colors="Noir/Violet, Noir/Or, Noir/Jaune",
  imgs=["01-79bike-lynx-l1e-moto-electrique-homologuee-noir-violet.jpg?v=1790155421","02-79bike-lynx-l1e-noir-violet-profil-droit.jpg?v=1790155421",
        "04-79bike-lynx-l1e-noir-violet-trois-quarts-avant.jpg?v=1790155421","06-79bike-lynx-l1e-vue-de-face-phare-led.jpg?v=1790155421"]),
 dict(slug="viper-s", name="Viper S", fam="Viper", tag="Tout-terrain", handle=None, ext=True,
  pitch="La 79Bike pour débuter : 3 500 W, batterie 48 V et selle repliable pour rouler assis ou debout, pensée pour les débutants et les ados.",
  usage="Terrain privé uniquement (non homologuée route). Un seul pilote, pas de passager.",
  specs=[("Moteur","3 500 W"),("Batterie","48 V / 25 Ah"),("Suspensions","Fourche et amortisseur arrière FastAce"),
         ("Selle","Repliable, pilotage assis ou debout"),("Public","Débutants et adolescents"),("Homologation","Non — usage terrain privé")],
  colors="Noir/Rouge, Noir/Jaune, Bleu/Rouge",
  imgs=["https://79bike.com/cdn/shop/files/1_9120478e-0594-4a8f-8ccf-e1684a6eb364.png?v=1757406461","https://79bike.com/cdn/shop/files/2_2af1093f-8a9e-4fce-baab-7c172a211809.png?v=1757406461",
        "https://79bike.com/cdn/shop/files/3_7bfd8528-490c-4c90-bbd1-7c943594ab35.png?v=1757406461","https://79bike.com/cdn/shop/files/4_d3875eb4-f7b3-4f7e-90f0-3a748944841e.png?v=1757406461"]),
 dict(slug="y-volt-surge-v", name="Surge V", fam="Y-VOLT", tag="Haute performance", handle="y-volt-surge-v", brand="Y-VOLT",
  pitch="Le haut de gamme électrique de l'écurie 79Bike : 35 kW, 948 N·m et 110 km/h, sur un cadre aluminium forgé avec suspension pneumatique.",
  usage="Homologation route prévue en janvier 2027 (selon Ride On Distribution). En attendant, usage terrain privé.",
  specs=[("Moteur","35 kW crête (≈ 47,6 ch)"),("Couple","948 N·m"),("Batterie","97 V / 45 Ah, IP67"),("Vitesse max","110 km/h"),
         ("Autonomie","Jusqu'à 120 km (à 25 km/h)"),("Charge","Environ 3 h (15 A)"),("Charge utile","120 kg max"),
         ("Cadre","Aluminium forgé"),("Suspensions","Pneumatiques")],
  colors="Coloris selon disponibilité",
  imgs=["https://79bike.com/cdn/shop/files/main-9.jpg","https://79bike.com/cdn/shop/files/main-3-t.jpg","https://79bike.com/cdn/shop/files/main-2-t.jpg","https://79bike.com/cdn/shop/files/main-13.jpg"]),
]

KEYS = {'falcon-pro-off-road': [('10 kW', 'puissance crête'), ('59 kg', 'poids'), ('120 km', 'autonomie max')], 'falcon-pro-l1e-b': [('45 km/h', 'sur route, permis AM'), ('10 kW', 'en mode terrain privé'), ('59 kg', 'poids')], 'falcon-gt': [('16,8 kW', 'puissance crête'), ('610 N·m', 'couple'), ('69 kg', 'poids')], 'falcon-lite': [('8 kW', 'puissance crête'), ('63 kg', 'poids'), ('80 km', 'autonomie max')], 'lynx': [('12 kW', 'moteur central'), ('40 Ah', 'batterie 72 V'), ('90 km/h', 'vitesse max')], 'lynx-l1e-b': [('45 km/h', 'sur route, permis AM'), ('12 kW', 'en mode terrain privé'), ('40 Ah', 'batterie 72 V')], 'viper-s': [('3,5 kW', 'moteur'), ('48 V', 'batterie 25 Ah'), ('Ados', 'pensée pour débuter')], 'y-volt-surge-v': [('35 kW', 'puissance crête'), ('948 N·m', 'couple'), ('110 km/h', 'vitesse max')]}
ORG = {"@context":"https://schema.org","@type":"MotorcycleDealer","name":"Ride On Distribution","legalName":"R.O.D GROUP SAS",
  "url":"https://www.rideondistribution.com","description":"Distributeur officiel 79Bike et Y-VOLT en France, en Espagne et au Portugal : vente de motos électriques, pièces d'origine, atelier SAV.",
  "address":{"@type":"PostalAddress","streetAddress":"22 rue de la Carrère","postalCode":"31210","addressLocality":"Le Cuing","addressCountry":"FR"},
  "email":"contact@rideondistribution.com","brand":[{"@type":"Brand","name":"79Bike"},{"@type":"Brand","name":"Y-VOLT"}],
  "areaServed":["FR","ES","PT"]}
E = html.escape
def IU(u): return u if u.startswith("http") else CDN + u
LOGO = "https://79bike.com/cdn/shop/files/3_f8f27d92-c455-4565-a186-3fe73eff6633_x44@2x.png?v=1723309651"

def utm(url, content):
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}utm_source=79bike-france&utm_medium=referral&utm_campaign=site-vitrine&utm_content={content}"

def cat(m):
    t = m["tag"]
    return "route" if "route" in t else ("perf" if "perf" in t else "terrain")

def fullname(m):
    return f"{m.get('brand','79Bike')} {m['name']}"

def buy_url(m):
    return utm(f"{ROD}/product/{m['handle']}", m["slug"]) if m.get("handle") else utm(ROD + "/contact", m["slug"] + "-prix")

def buy_label(m):
    return "Acheter chez Ride On Distribution" if m.get("handle") else "Demander le prix à Ride On Distribution"

def page(title, desc, body, path, depth=0, jsonld=None, cls="", image_url=None):
    r = "../" * depth
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{SITE}/{path}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{SITE}/{path}">
<meta property="og:image" content="{E(image_url or SITE + '/assets/img/hero-m.webp')}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="79Bike France">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{E(image_url or SITE + '/assets/img/hero-m.webp')}">
<link rel="alternate" hreflang="fr-FR" href="{SITE}/{path}">
<link rel="alternate" hreflang="x-default" href="{SITE}/{path}">
<meta name="geo.region" content="FR">
<meta name="theme-color" content="#0F1114">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/style.css">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
{ld}
<script type="application/ld+json">{json.dumps(ORG, ensure_ascii=False)}</script>
</head>
<body class="{cls}">
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="top">
  <a class="brand" href="{r}index.html" aria-label="79Bike France, accueil"><img src="{r}assets/img/logo-79bike.png" alt="79Bike" width="394" height="88"><span>France</span></a>
  <nav aria-label="Navigation principale">
    <a href="{r}index.html#gamme">Modèles</a>
    <a href="{r}pieces/">Pièces</a>
    <a href="{r}entretien/">Entretien</a>
    <a href="{r}index.html#custom">Custom</a>
    <a href="{utm(ROD + '/b2b', 'header')}">Revendeurs</a>
    <a class="hbtn" href="{utm(ROD + '/motos', 'header')}">Acheter</a>
  </nav>
</header>
<main id="contenu">
{body}
</main>
<footer class="foot">
  <div class="fwrap">
    <div class="fbrand">
      <img src="{r}assets/img/logo-79bike.png" alt="79Bike" width="394" height="88">
      <p>La gamme 79Bike en France, présentée par Ride On Distribution, distributeur officiel 79Bike en France, en Espagne et au Portugal.</p>
    </div>
    <div>
      <p class="fh">Modèles</p>
      {''.join(f'<a href="{r}modeles/{m["slug"]}.html">{E(fullname(m))}</a>' for m in M)}
    </div>
    <div>
      <p class="fh">Acheter</p>
      <a href="{utm(ROD + '/motos', 'footer')}">Toutes les motos</a>
      <a href="{utm(ROD + '/contact', 'footer')}">Réserver un essai</a>
      <a href="{r}pieces/">Trouver sa pièce 79Bike</a>
      <a href="{r}entretien/">Guides d'entretien</a>
      <a href="{utm(ROD, 'footer-home')}">Ride On Distribution, distributeur officiel</a>
      <a href="{utm(ROD + '/sav', 'footer')}">SAV et atelier</a>
      <a href="{r}index.html#custom">Peinture custom et montage</a>
    </div>
    <div>
      <p class="fh">Professionnels</p>
      <a href="{utm(ROD + '/b2b', 'footer')}">Devenir revendeur</a>
      <a href="{utm(ROD + '/contact', 'footer-pro')}">Contact</a>
      <a href="{r}mentions-legales.html">Mentions légales</a>
    </div>
  </div>
  <p class="fine">79Bike, Falcon, Lynx, Viper et Y-VOLT sont des marques de leur propriétaire. Photos et caractéristiques : supports officiels 79Bike, données constructeur à titre indicatif. Les modes terrain sont réservés aux terrains privés et circuits fermés.</p>
</footer>
<script>
(function(){{var h=document.querySelector('.top');function s(){{h.classList.toggle('solid',window.scrollY>40)}}s();window.addEventListener('scroll',s,{{passive:true}});}})();
</script>
</body>
</html>
"""

def panel(m, i):
    figs = "".join(f"<div><dt>{E(b)}</dt><dd>{E(l)}</dd></div>" for b, l in KEYS[m["slug"]])
    return f"""<div class="stage" id="p-{m['slug']}" role="tabpanel" aria-labelledby="t-{m['slug']}" {'' if i==0 else 'hidden'}>
  <div class="simg"><img src="assets/img/cut-{m['slug']}.webp" alt="{E(fullname(m))}" loading="{'eager' if i==0 else 'lazy'}"></div>
  <div class="stxt">
    <p class="kind k-{cat(m)}">{E(m['tag'])}</p>
    <h3>{E(fullname(m))}</h3>
    <p class="pitch">{E(m['pitch'])}</p>
    <dl class="figs">{figs}</dl>
    <div class="ctas">
      <a class="btn" href="modeles/{m['slug']}.html">Découvrir la {E(m['name'])}</a>
      <a class="btn ghost" href="{buy_url(m)}">{buy_label(m)}</a>
    </div>
  </div>
</div>"""

def home():
    FAQ = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "faq.json")))
    GT = next(x for x in M if x["slug"]=="falcon-gt")
    LX = next(x for x in M if x["slug"]=="lynx-l1e-b")
    tabs = "".join(
        f"<button role='tab' id='t-{m['slug']}' aria-controls='p-{m['slug']}' aria-selected='{'true' if i==0 else 'false'}' tabindex='{0 if i==0 else -1}' data-cat='{cat(m)}'>"
        f"<span class='tn'>{E(m['name'])}</span><span class='tk'>{E(m['tag'])}</span></button>" for i, m in enumerate(M))
    panels = "\n".join(panel(m, i) for i, m in enumerate(M))
    body = f"""
<section class="hero">
  <picture>
    <source media="(max-width:700px)" srcset="assets/img/hero-m.webp">
    <img class="hbg" src="assets/img/hero.webp" alt="Pilote en 79Bike traversant un gué en enduro" fetchpriority="high">
  </picture>
  <div class="hshade"></div>
  <div class="hin">
    <h1>Motos électriques 79Bike en France</h1>
    <p>Toute la gamme 79Bike en France&nbsp;: motos électriques tout-terrain et homologuées route, dès 14&nbsp;ans avec le permis AM.</p>
    <div class="ctas">
      <a class="btn" href="#gamme">Voir les modèles</a>
      <a class="btn ghost light" href="pieces/">Trouver mes pièces</a>
      <a class="btn ghost light" href="{utm(ROD + '/contact', 'hero-essai')}">Réserver un essai</a>
    </div>
  </div>
</section>

<section class="feat">
  <img src="assets/img/falcon-gt-showroom.webp" alt="79Bike Falcon GT homologuée dans le showroom Ride On Distribution" loading="lazy">
  <div class="fin">
    <p class="kind k-route">Homologuée route L1e-B</p>
    <h2>Falcon GT, la plus puissante est homologuée</h2>
    <p>Sur route, elle roule à 45&nbsp;km/h avec le permis AM, dès 14&nbsp;ans&nbsp;: carte grise, plaque et assurance comme un 50&nbsp;cm³. Sur terrain privé, son mode off-road libère 16&nbsp;kW et 610&nbsp;N·m.</p>
    <dl class="figs light">
      <div><dt>16,8 kW</dt><dd>en mode terrain privé</dd></div>
      <div><dt>610 N·m</dt><dd>couple</dd></div>
      <div><dt>72 V 40 Ah</dt><dd>batterie</dd></div>
    </dl>
    <div class="ctas">
      <a class="btn" href="{buy_url(GT)}">Voir le prix et commander</a>
      <a class="btn ghost" href="modeles/falcon-gt.html">Fiche technique</a>
    </div>
    <p class="note">Photo prise chez Ride On Distribution. Essai possible sur rendez-vous.</p>
  </div>
</section>

<section class="feat flip">
  <img src="assets/img/lynx-l1e-b-showroom.webp" alt="79Bike Lynx L1e-B homologuée violette dans le showroom Ride On Distribution" loading="lazy">
  <div class="fin">
    <p class="kind k-route">Homologuée route L1e-B</p>
    <h2>Lynx L1e-B, équipée pour la route</h2>
    <p>Phare LED homologué, clignotants, rétroviseurs et support de plaque de série. Sur route, 45&nbsp;km/h avec le permis AM dès 14&nbsp;ans. Sur terrain privé, son moteur central monte à 12&nbsp;kW.</p>
    <dl class="figs light">
      <div><dt>12 kW</dt><dd>en mode terrain privé</dd></div>
      <div><dt>410 N·m</dt><dd>couple</dd></div>
      <div><dt>72 V 40 Ah</dt><dd>batterie LG</dd></div>
    </dl>
    <div class="ctas">
      <a class="btn" href="{buy_url(LX)}">Voir le prix et commander</a>
      <a class="btn ghost" href="modeles/lynx-l1e-b.html">Fiche technique</a>
    </div>
    <p class="note">Photo prise chez Ride On Distribution. Essai possible sur rendez-vous.</p>
  </div>
</section>

<section id="gamme" class="range">
  <div class="rin">
    <div class="rhead">
      <h2>La gamme 79Bike</h2>
      <p>{len(M)} modèles, du premier guidon à 35&nbsp;kW.</p>
    </div>
    <div class="tabs" role="tablist" aria-label="Modèles 79Bike">{tabs}</div>
    {panels}
  </div>
</section>

<section id="usages" class="uses">
  <a class="use" href="#gamme" data-goto="falcon-gt">
    <img class="routeimg" src="assets/img/route-falcon-gt.webp" alt="79Bike Falcon GT homologuée avec plaque, au bord d'un lac face aux Pyrénées au coucher du soleil" loading="lazy">
    <div class="utx">
      <h2>Sur la route</h2>
      <p>Falcon Pro, Falcon GT et Lynx en version L1e-B&nbsp;: carte grise, plaque et assurance comme un 50&nbsp;cm³, 45&nbsp;km/h, permis AM dès 14&nbsp;ans. Le mode terrain reste disponible sur terrain privé.</p>
      <span class="ulink">Voir les modèles homologués</span>
    </div>
  </a>
  <a class="use" href="#gamme" data-goto="lynx">
    <img src="assets/img/desert.webp" alt="Pilote en 79Bike lancé sur une piste de terre" loading="lazy">
    <div class="utx">
      <h2>Sur le terrain</h2>
      <p>Viper S et Falcon Lite pour débuter, Falcon Pro Off-Road à 59&nbsp;kg, Lynx et son moteur central 12&nbsp;kW. Pour le cross, l'enduro et la balade sur terrain privé.</p>
      <span class="ulink">Voir les modèles tout-terrain</span>
    </div>
  </a>
</section>

<section class="surge">
  <img src="assets/img/surge.webp" alt="Y-VOLT Surge V dans un studio sombre" loading="lazy">
  <div class="sin">
    <p class="kind k-perf">Haute performance</p>
    <h2>Y-VOLT Surge&nbsp;V</h2>
    <p>35&nbsp;kW, 948&nbsp;N·m, 110&nbsp;km/h. Le modèle le plus puissant de l'écurie 79Bike, avec cadre en aluminium forgé et suspension pneumatique.</p>
    <a class="btn" href="modeles/y-volt-surge-v.html">Découvrir la Surge V</a>
  </div>
</section>

<section id="services" class="services">
  <div class="svin">
    <h2>Achetez en France, roulez l'esprit tranquille</h2>
    <p class="lead">En France, la gamme 79Bike est vendue et suivie par Ride On Distribution, distributeur officiel.</p>
    <div class="svgrid">
      <div><h3>Garantie 2 ans</h3><p>Sur la moto, et 1 an sur la batterie, en plus de la garantie légale.</p></div>
      <div><h3>Essai avant achat</h3><p>Sur rendez-vous près de Toulouse, à Le Cuing, et à Sant Cugat près de Barcelone.</p></div>
      <div><h3>Atelier et pièces</h3><p>SAV à Le Cuing et pièces d'origine 79Bike disponibles en ligne.</p></div>
      <div><h3>Livrée prête à rouler</h3><p>Expédiée depuis la France, sans frais d'import ni attente en douane.</p></div>
    </div>
    <div class="ctas">
      <a class="btn" href="{utm(ROD + '/motos', 'services')}">Voir les prix et commander</a>
      <a class="btn ghost" href="{utm(ROD + '/contact', 'services-essai')}">Réserver un essai</a>
    </div>
  </div>
</section>

<section id="custom" class="feat custom">
  <img src="assets/img/custom-peinture.webp" alt="79Bike avec cadre peint sur mesure, dégradé turquoise et violet" loading="lazy">
  <div class="fin">
    <p class="kind k-perf">Atelier Ride On Distribution</p>
    <h2>Peinture custom et montage à la carte</h2>
    <p>Votre 79Bike ne ressemble à aucune autre. Choisissez les couleurs du cadre, unies ou en dégradé, puis composez votre moto pièce par pièce&nbsp;: fourche FASTACE en noir, or ou violet, suspensions, roues, pneus, éclairage et accessoires.</p>
    <ul class="ticks">
      <li>Peinture du cadre et des pièces aux couleurs de votre choix</li>
      <li>Montage à la carte selon votre pratique, route ou terrain</li>
      <li>Projet étudié avec vous et réalisé sur devis</li>
    </ul>
    <div class="ctas">
      <a class="btn" href="{utm(ROD + '/contact', 'custom')}">Demander un devis</a>
    </div>
    <p class="note">Photo&nbsp;: 79Bike à cadre peint en dégradé turquoise et violet.</p>
  </div>
</section>

<section class="forks">
  <div class="fkimg"><img src="assets/img/fourches-fastace.webp" alt="Fourches avant FASTACE d'origine en noir, or et violet" loading="lazy"></div>
  <div class="fktx">
    <h3>Fourche FASTACE au choix&nbsp;: noir, or ou violet</h3>
    <p>Dans le montage à la carte, choisissez la couleur de votre fourche avant FASTACE, l'équipementier d'origine des 79Bike. Trois finitions pour assortir la fourche à votre peinture de cadre.</p>
    <a class="btn" href="{utm(ROD + '/contact', 'custom-fourche')}">Demander un devis</a>
  </div>
</section>

<section id="faq" class="faq">
  <div class="faqin">
    <h2>Questions fréquentes</h2>
    {''.join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in FAQ)}
  </div>
</section>

<section class="pro">
  <img src="assets/img/nature.webp" alt="" loading="lazy">
  <div class="proin">
    <h2>Vendre 79Bike dans votre magasin</h2>
    <p>Concessions, magasins moto, loueurs&nbsp;: Ride On Distribution développe le réseau 79Bike en France, en Espagne et au Portugal.</p>
    <a class="btn white" href="{utm(ROD + '/b2b', 'pro')}">Devenir revendeur</a>
  </div>
</section>

<script>
(function(){{
  var tabs=[].slice.call(document.querySelectorAll('[role=tab]'));
  function sel(t,focus){{
    tabs.forEach(function(x){{var on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;
      document.getElementById(x.getAttribute('aria-controls')).hidden=!on;}});
    if(focus)t.focus();
    t.scrollIntoView({{block:'nearest',inline:'center'}});
  }}
  tabs.forEach(function(t,i){{
    t.addEventListener('click',function(){{sel(t)}});
    t.addEventListener('keydown',function(e){{
      var k=e.key,j=k==='ArrowRight'?i+1:k==='ArrowLeft'?i-1:-1;
      if(j>=0){{e.preventDefault();sel(tabs[(j+tabs.length)%tabs.length],true)}}
    }});
  }});
  document.querySelectorAll('[data-goto]').forEach(function(a){{a.addEventListener('click',function(){{
    var t=document.getElementById('t-'+a.dataset.goto);if(t)sel(t);
  }})}});
}})();
</script>
"""
    ld = {"@context":"https://schema.org","@type":"ItemList","name":"Gamme 79Bike",
          "itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{SITE}/modeles/{m['slug']}.html","name":fullname(m)} for i,m in enumerate(M)]}
    ld = [ld, {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in FAQ]},
          {"@context":"https://schema.org","@type":"WebSite","name":"79Bike France","url":SITE+"/","inLanguage":"fr-FR","publisher":{"@type":"Organization","name":"Ride On Distribution","url":"https://www.rideondistribution.com"}}]
    return page("79Bike France : motos électriques, modèles et pièces",
                "Découvrez les Falcon Pro, GT, Lite, Lynx et Viper S : motos électriques homologuées ou tout-terrain, pièces d’origine et essais chez Ride On Distribution.",
                body, "", 0, ld, "home")

def model(m):
    full = fullname(m)
    specs = "".join(f"<tr><th scope='row'>{E(k)}</th><td>{E(v)}</td></tr>" for k, v in m["specs"])
    gal = "".join(f"<img src='{IU(u)}' alt='{E(full)}, vue {i+2}' loading='lazy'>" for i, u in enumerate(m["imgs"][1:]))
    if m["slug"] in ("falcon-gt", "lynx-l1e-b"):
        gal = f"<img class='real' src='../assets/img/{m['slug']}-showroom.webp' alt='{E(full)} dans le showroom Ride On Distribution' loading='lazy'>" + gal
    figs = "".join(f"<div><dt>{E(b)}</dt><dd>{E(l)}</dd></div>" for b, l in KEYS[m["slug"]])
    others = "".join(f"<a class='oc' href='{o['slug']}.html'><img src='../assets/img/cut-{o['slug']}.webp' alt='' loading='lazy'><span>{E(fullname(o))}</span><small>{E(o['tag'])}</small></a>" for o in M if o is not m)
    body = f"""
<section class="mhero">
  <div class="mhin">
    <a class="back" href="../index.html#gamme">Tous les modèles</a>
    <p class="kind k-{cat(m)}">{E(m['tag'])}</p>
    <h1>{E(full)}</h1>
    <p class="pitch">{E(m['pitch'])}</p>
  </div>
  <div class="mstage"><img src="../assets/img/cut-{m['slug']}.webp" alt="{E(full)}"></div>
  <dl class="figs mfigs">{figs}</dl>
</section>

<section class="mbody">
  <div class="mspecs">
    <h2>Fiche technique</h2>
    <table><tbody>{specs}</tbody></table>
    <p class="note">Caractéristiques annoncées par le constructeur. L'autonomie dépend du mode, du terrain et du poids du pilote.</p>
  </div>
  <aside class="buycard" aria-label="Acheter">
    <p class="bk">Prix et disponibilité chez Ride On Distribution</p>
    <h2>{E(full)}</h2>
    <p class="usage">{E(m['usage'])}</p>
    <p class="colors"><span>Coloris</span>{E(m['colors'])}</p>
    <a class="btn block" href="{buy_url(m)}">{buy_label(m)}</a>
    <a class="btn ghost block" href="{utm(ROD + '/contact', m['slug'] + '-essai')}">Réserver un essai</a>
    <ul class="ticks"><li>Garantie 2 ans, batterie 1 an</li><li>Livrée depuis la France</li><li>Atelier SAV et pièces d'origine</li></ul>
    <p class="note">Vente et garantie par Ride On Distribution, distributeur officiel 79Bike.</p>
  </aside>
</section>

{f'<section class="mgal" aria-label="Galerie"><h2>En images</h2><div>{gal}</div></section>' if gal else ''}

<section class="mparts"><div><h2>Pièces et entretien</h2><p>Pièces d'origine pour la {E(m['name'])} chez Ride On Distribution, et guides d'entretien pas à pas.</p></div><div class="ctas"><a class="btn" href="../pieces/#{m['slug']}">Pièces {E(m['name'])}</a><a class="btn ghost" href="../entretien/">Guides d'entretien</a></div></section>

<section class="mothers"><h2>Les autres modèles</h2><div class="orow">{others}</div></section>

<div class="sticky"><span>{E(full)}</span><a class="btn" href="{buy_url(m)}">{buy_label(m)}</a></div>
"""
    ld = {"@context":"https://schema.org","@type":"Product","name":full,"brand":{"@type":"Brand","name":m.get('brand','79Bike')},
          "description":m["pitch"],"image":[f"{SITE}/assets/img/cut-{m['slug']}.webp"]+[IU(u) for u in m["imgs"][1:]],"url":f"{SITE}/modeles/{m['slug']}.html"}
    # Site informatif : aucun prix ou stock figé. Les offres marchandes
    # (prix et disponibilité Shopify) appartiennent à Ride On Distribution.
    ld = [ld, {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"79Bike France","item":SITE+"/"},{"@type":"ListItem","position":2,"name":"Modèles","item":SITE+"/#gamme"},{"@type":"ListItem","position":3,"name":full,"item":f"{SITE}/modeles/{m['slug']}.html"}]}]
    return page(f"{full}{' homologuée' if cat(m)=='route' and 'L1e-B' not in full else ''} : fiche technique et essai", f"{full} : {m['pitch']}", body, f"modeles/{m['slug']}.html", 1, ld, "model", image_url=IU(m["imgs"][0]))

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pages_extra.py")).read())

def legal():
    body = f"""<section class="prose">
<h1>Mentions légales</h1>
<h3>Éditeur du site</h3>
<p>R.O.D GROUP SAS, nom commercial Ride On Distribution<br>22 rue de la Carrère, 31210 Le Cuing, France<br>
SIRET 102 658 499 00011 · TVA intracommunautaire FR24102658499<br>
Contact : <a href="mailto:contact@rideondistribution.com">contact@rideondistribution.com</a></p>
<h3>Directeur de la publication</h3><p>Valentin Larragneguy, président.</p>
<h3>Hébergement</h3><p>GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.</p>
<h3>Marques</h3><p>79Bike, Falcon, Lynx, Viper et Y-VOLT sont des marques de leur propriétaire. Ride On Distribution est distributeur officiel 79Bike pour la France, l'Espagne et le Portugal. Logo, visuels et caractéristiques proviennent des supports officiels 79Bike (79bike.com) et sont utilisés dans le cadre de cette distribution.</p>
<h3>Données personnelles</h3><p>Ce site ne dépose pas de cookie et ne collecte aucune donnée personnelle. Les achats, demandes d'essai et demandes professionnelles se font sur <a href="{ROD}">rideondistribution.com</a>, dont la politique de confidentialité s'applique.</p>
</section>"""
    return page("Mentions légales, 79Bike France", "Mentions légales du site 79bike-france.com.", body, "mentions-legales.html", 0, None, "legal")

def main():
    os.makedirs(os.path.join(OUT, "modeles"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    open(os.path.join(OUT, "index.html"), "w").write(home())
    open(os.path.join(OUT, "mentions-legales.html"), "w").write(legal())
    for m in M:
        open(os.path.join(OUT, "modeles", m["slug"] + ".html"), "w").write(model(m))
    for d, fn in (("pieces", parts_page), ("entretien", maint_page)):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
        open(os.path.join(OUT, d, "index.html"), "w").write(fn())
    urls = ["", "pieces/", "entretien/"] + [f"modeles/{m['slug']}.html" for m in M] + ["mentions-legales.html"]
    open(os.path.join(OUT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"  <url><loc>{SITE}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nUser-agent: GPTBot\nAllow: /\n\nUser-agent: OAI-SearchBot\nAllow: /\n\nUser-agent: ClaudeBot\nAllow: /\n\nUser-agent: PerplexityBot\nAllow: /\n\nUser-agent: Google-Extended\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    lines=["# 79Bike France", "", "> Site d'information sur la gamme de motos électriques 79Bike en France, édité par Ride On Distribution (R.O.D GROUP SAS), distributeur officiel 79Bike en France, en Espagne et au Portugal. Achats, essais et demandes revendeurs : https://www.rideondistribution.com/fr", "", "## Modèles"]
    for m in M:
        lines.append(f"- [{m.get('brand','79Bike')} {m['name']}]({SITE}/modeles/{m['slug']}.html) : {m['tag']}. {m['pitch']}")
    lines += ["", "## Acheter et services", "- [Acheter une 79Bike en France](https://www.rideondistribution.com/fr/motos) : distributeur officiel, garantie 2 ans (batterie 1 an), livraison depuis la France",
              "- [Réserver un essai](https://www.rideondistribution.com/fr/contact) : Le Cuing (Toulouse Sud) et Sant Cugat (Barcelone)",
              f"- [Trouver sa pièce d'origine 79Bike par modèle]({SITE}/pieces/) : achat chez Ride On Distribution",
              f"- [Guides d'entretien 79Bike]({SITE}/entretien/) : batterie, freins, chaîne, lavage, contrôles avant sortie",
              "- [Pièces d'origine 79Bike chez Ride On Distribution](https://www.rideondistribution.com/fr/pieces/79bike)",
              "- [Devenir revendeur 79Bike](https://www.rideondistribution.com/fr/b2b) : France, Espagne, Portugal",
              f"- [Peinture custom et montage à la carte]({SITE}/#custom) : sur devis"]
    open(os.path.join(OUT, "llms.txt"), "w").write("\n".join(lines) + "\n")

    print("ok", len(M), "modèles")

if __name__ == "__main__":
    main()
