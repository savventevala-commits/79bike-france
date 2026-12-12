# -*- coding: utf-8 -*-
"""Génère le site vitrine statique 79bike-france.com (FR)."""
import os, html, json

OUT = os.path.join(os.path.dirname(__file__), "dist")
ROD = "https://www.rideondistribution.com/fr"
CDN = "https://cdn.shopify.com/s/files/1/0981/5814/9979/files/"
SITE = "https://www.79bike-france.com"

M = [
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
 dict(slug="falcon-gt", name="Falcon GT L1e-B", fam="Falcon", tag="Homologuée route", handle="79bike-falcon-gt-16000w",
  pitch="Le modèle le plus puissant de la gamme : 16 000 W et 610 N·m en mode off-road, homologuée L1e-B pour la route.",
  usage="Route à 45 km/h (L1e-B). Mode off-road jusqu'à 95 km/h réservé aux terrains privés.",
  specs=[("Catégorie","L1e-B (cyclomoteur)"),("Moteur","16 000 W crête"),("Couple","610 N·m"),("Batterie","72 V / 40 Ah (≈ 2,9 kWh), IP67"),
         ("Charge","3 à 4 h"),("Vitesse","45 km/h route · 95 km/h off-road (terrain privé)"),("Autonomie","Jusqu'à 120 km selon usage"),
         ("Poids","69 kg batterie incluse"),("Hauteur de selle","820 mm"),("Freins","Disques 220 mm AV/AR"),
         ("Fourche","FastAce réglable (précharge, détente, compression)"),("Pneus","AV 70/100-19 · AR 90/90-18")],
  colors="Coloris selon disponibilité",
  imgs=["FalconGT_72V40AHElectricDirtBike_1600x_b4564126-83ca-4768-8396-b21e8c70681b.webp?v=1782599393",
        "22ea0211722a2d923b16beb32d4cad6_1_8e78dd2e-2f0e-499c-8c3d-8a4543614d18.png?v=1782599392"]),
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

KEYS = {'falcon-pro-off-road': [('10 kW', 'puissance crête'), ('59 kg', 'poids'), ('120 km', 'autonomie max')], 'falcon-pro-l1e-b': [('45 km/h', 'sur route, permis AM'), ('10 kW', 'en mode terrain privé'), ('59 kg', 'poids')], 'falcon-gt': [('16 kW', 'puissance crête'), ('610 N·m', 'couple'), ('69 kg', 'poids')], 'falcon-lite': [('8 kW', 'puissance crête'), ('63 kg', 'poids'), ('80 km', 'autonomie max')], 'lynx': [('12 kW', 'moteur central'), ('40 Ah', 'batterie 72 V'), ('90 km/h', 'vitesse max')], 'lynx-l1e-b': [('45 km/h', 'sur route, permis AM'), ('12 kW', 'en mode terrain privé'), ('40 Ah', 'batterie 72 V')], 'viper-s': [('3,5 kW', 'moteur'), ('48 V', 'batterie 25 Ah'), ('Ados', 'pensée pour débuter')], 'y-volt-surge-v': [('35 kW', 'puissance crête'), ('948 N·m', 'couple'), ('110 km/h', 'vitesse max')]}
E = html.escape
def IU(u): return u if u.startswith("http") else CDN + u
LOGO = "https://79bike.com/cdn/shop/files/3_f8f27d92-c455-4565-a186-3fe73eff6633_x44@2x.png?v=1723309651"

def utm(url, content):
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}utm_source=79bike-france&utm_medium=referral&utm_campaign=site-vitrine&utm_content={content}"

def cat(m):
    t = m["tag"]
    return "route" if "route" in t else ("perf" if "perf" in t else "terrain")

def page(title, desc, body, path, depth=0, jsonld=None):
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
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@600;800;900&family=Figtree:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/style.css">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
{ld}
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="top">
  <a class="brand" href="{r}index.html" aria-label="79Bike France, accueil"><img src="{LOGO}" alt="79Bike"><span>France</span></a>
  <nav aria-label="Navigation principale">
    <a href="{r}index.html#gamme">La gamme</a>
    <a href="{r}index.html#choisir">Route ou terrain</a>
    <a href="{r}index.html#acheter">Acheter</a>
    <a class="pro" href="{utm(ROD + '/b2b', 'header')}">Espace pro</a>
  </nav>
</header>
<main id="contenu">
{body}
</main>
<footer class="foot">
  <div class="fwrap">
    <div class="fbrand">
      <img src="{LOGO}" alt="79Bike">
      <p>Site consacré à la gamme 79Bike en France, édité par Ride On Distribution, distributeur officiel 79Bike en France, en Espagne et au Portugal.</p>
    </div>
    <div>
      <p class="fh">Acheter</p>
      <a href="{utm(ROD + '/motos', 'footer')}">Toutes les motos</a>
      <a href="{utm(ROD + '/pieces/79bike', 'footer')}">Pièces d'origine 79Bike</a>
      <a href="{utm(ROD + '/sav', 'footer')}">SAV et atelier</a>
    </div>
    <div>
      <p class="fh">Contact</p>
      <a href="{utm(ROD + '/contact', 'footer')}">Demander un essai</a>
      <a href="{utm(ROD + '/b2b', 'footer')}">Devenir revendeur</a>
      <a href="{r}mentions-legales.html">Mentions légales</a>
    </div>
  </div>
  <p class="fine">79Bike, Falcon, Lynx, Viper et Y-VOLT sont des marques de leur propriétaire. Caractéristiques annoncées par le constructeur, à titre indicatif. Les modes terrain sont réservés aux terrains privés et circuits fermés.</p>
</footer>
</body>
</html>
"""

def row(m, i):
    k = KEYS[m["slug"]]
    figs = "".join(f"<div><dt>{E(b)}</dt><dd>{E(l)}</dd></div>" for b, l in k)
    side = "flip" if i % 2 else ""
    return f"""<article class="bike {side}" data-cat="{cat(m)}">
  <a class="bimg" href="modeles/{m['slug']}.html" tabindex="-1" aria-hidden="true"><img src="{IU(m['imgs'][0])}" alt="" loading="lazy"></a>
  <div class="btxt">
    <p class="tag t-{cat(m)}">{E(m['tag'])}</p>
    <h3><a href="modeles/{m['slug']}.html"><span class="bb">{E(m.get('brand','79Bike'))}</span> {E(m['name'])}</a></h3>
    <p class="pitch">{E(m['pitch'])}</p>
    <dl class="figs">{figs}</dl>
    <a class="link" href="modeles/{m['slug']}.html">Voir la fiche {E(m['name'])}</a>
  </div>
</article>"""

def home():
    rows = "\n".join(row(m, i) for i, m in enumerate(M))
    body = f"""
<section class="hero">
  <div class="plate" aria-hidden="true"><span>79</span></div>
  <img class="hbike" src="assets/falcon-pro-hero.png" alt="79Bike Falcon Pro noire et violette">
  <div class="htxt">
    <h1>Toute la gamme 79Bike, en&nbsp;France.</h1>
    <p>Falcon, Lynx, Viper S et Y-VOLT Surge V : les motos électriques 79Bike, en version terrain ou homologuée route dès 14 ans.</p>
    <div class="ctas">
      <a class="btn" href="#gamme">Découvrir les {len(M)} modèles</a>
      <a class="btn line" href="{utm(ROD + '/motos', 'hero')}">Acheter chez Ride On Distribution</a>
    </div>
  </div>
</section>

<section class="strip" aria-label="En bref">
  <p><b>Distributeur officiel</b> Ride On Distribution, France, Espagne, Portugal</p>
  <p><b>Garantie 2 ans</b> moto, 1 an batterie</p>
  <p><b>Essai</b> sur rendez-vous près de Toulouse et à Barcelone</p>
</section>

<section id="gamme" class="range">
  <div class="rhead">
    <h2>La gamme</h2>
    <div class="filter" role="group" aria-label="Filtrer les modèles">
      <button type="button" aria-pressed="true" data-f="all">Tous</button>
      <button type="button" aria-pressed="false" data-f="route">Homologuées route</button>
      <button type="button" aria-pressed="false" data-f="terrain">Terrain</button>
      <button type="button" aria-pressed="false" data-f="perf">Haute performance</button>
    </div>
  </div>
  <div class="bikes">{rows}</div>
</section>

<section id="choisir" class="choose">
  <h2>Route ou terrain ?</h2>
  <div class="cols">
    <div>
      <h3>Vous voulez rouler sur route</h3>
      <p>Prenez une version homologuée L1e-B : Falcon Pro, Falcon GT ou Lynx. Carte grise, plaque et assurance comme un 50 cm³, conduite dès 14 ans avec le permis AM, à 45 km/h. Le mode terrain reste disponible, uniquement sur terrain privé.</p>
    </div>
    <div>
      <h3>Vous roulez sur terrain privé</h3>
      <p>La Viper S et la Falcon Lite pour débuter, la Falcon Pro Off-Road pour ses 59 kg, la Lynx pour son moteur central 12 kW, la Falcon GT et la Y-VOLT Surge V quand vous voulez de la puissance.</p>
    </div>
  </div>
</section>

<section id="acheter" class="buy">
  <div class="bcol">
    <h2>Acheter une 79Bike</h2>
    <p>En France, les motos 79Bike sont vendues par Ride On Distribution, distributeur officiel. Livraison depuis la France, garantie 2 ans, atelier SAV à Le Cuing (Toulouse Sud), pièces d'origine et essai sur rendez-vous.</p>
    <div class="ctas">
      <a class="btn" href="{utm(ROD + '/motos', 'acheter')}">Voir les prix et commander</a>
      <a class="btn line" href="{utm(ROD + '/contact', 'essai')}">Réserver un essai</a>
    </div>
  </div>
  <div class="bcol pro">
    <h2>Vous êtes professionnel ?</h2>
    <p>Concession, magasin moto, loueur : pour vendre 79Bike en France, en Espagne ou au Portugal, faites votre demande auprès de Ride On Distribution.</p>
    <a class="btn dark" href="{utm(ROD + '/b2b', 'b2b')}">Devenir revendeur</a>
  </div>
</section>

<script>
(function(){{
  var btns=document.querySelectorAll('.filter button'),bikes=document.querySelectorAll('.bike');
  btns.forEach(function(b){{b.addEventListener('click',function(){{
    var f=b.dataset.f;
    btns.forEach(function(x){{x.setAttribute('aria-pressed',x===b?'true':'false')}});
    bikes.forEach(function(k){{k.hidden=!(f==='all'||k.dataset.cat===f)}});
  }})}});
}})();
</script>
"""
    ld = {"@context":"https://schema.org","@type":"ItemList","name":"Gamme 79Bike",
          "itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{SITE}/modeles/{m['slug']}.html","name":f"{m.get('brand','79Bike')} {m['name']}"} for i,m in enumerate(M)]}
    return page("79Bike France : toute la gamme de motos électriques 79Bike",
                f"Toute la gamme 79Bike en France : Falcon Pro, Falcon GT, Falcon Lite, Lynx, Viper S, Y-VOLT Surge V. Versions terrain ou homologuées L1e-B, permis AM dès 14 ans.",
                body, "", 0, ld)

def model(m):
    full = f"{m.get('brand','79Bike')} {m['name']}"
    others = "".join(f"<a href='{o['slug']}.html'>{E(o.get('brand','79Bike'))} {E(o['name'])}</a>" for o in M if o is not m)
    specs = "".join(f"<tr><th scope='row'>{E(k)}</th><td>{E(v)}</td></tr>" for k, v in m["specs"])
    gal = "".join(f"<img src='{IU(u)}' alt='{E(full)}, vue {i+2}' loading='lazy'>" for i, u in enumerate(m["imgs"][1:]))
    figs = "".join(f"<div><dt>{E(b)}</dt><dd>{E(l)}</dd></div>" for b, l in KEYS[m["slug"]])
    buy = utm(f"{ROD}/product/{m['handle']}", m["slug"]) if m.get("handle") else utm(ROD + "/contact", m["slug"] + "-prix")
    buylabel = "Voir le prix et commander" if m.get("handle") else "Demander le prix"
    body = f"""
<section class="mhero">
  <div class="mtop">
    <a class="back" href="../index.html#gamme">Toute la gamme</a>
    <p class="tag t-{cat(m)}">{E(m['tag'])}</p>
    <h1><span class="bb">{E(m.get('brand','79Bike'))}</span> {E(m['name'])}</h1>
  </div>
  <div class="mimg"><img src="{IU(m['imgs'][0])}" alt="{E(full)}"></div>
  <div class="mside">
    <p class="pitch">{E(m['pitch'])}</p>
    <dl class="figs">{figs}</dl>
    <p class="usage">{E(m['usage'])}</p>
    <p class="colors">Coloris : {E(m['colors'])}</p>
    <div class="ctas">
      <a class="btn" href="{buy}">{buylabel}</a>
      <a class="btn line" href="{utm(ROD + '/contact', m['slug'] + '-essai')}">Demander un essai</a>
    </div>
    <p class="note">Vente, livraison et garantie par Ride On Distribution, distributeur officiel 79Bike.</p>
  </div>
</section>
<section class="mspecs">
  <h2>Fiche technique</h2>
  <table><tbody>{specs}</tbody></table>
  <p class="note">Caractéristiques annoncées par le constructeur. L'autonomie dépend du mode, du terrain et du poids du pilote.</p>
</section>
{f'<section class="mgal" aria-label="Galerie">{gal}</section>' if gal else ''}
<section class="mbuy">
  <h2>La {E(m['name'])}, prête à rouler en France</h2>
  <p>Livraison depuis la France, garantie 2 ans (batterie 1 an), atelier SAV et pièces d'origine.</p>
  <a class="btn" href="{buy}">{buylabel}</a>
</section>
<nav class="others" aria-label="Autres modèles"><h2>Les autres modèles</h2><div>{others}</div></nav>
"""
    ld = {"@context":"https://schema.org","@type":"Product","name":full,"brand":{"@type":"Brand","name":m.get('brand','79Bike')},
          "description":m["pitch"],"image":[IU(u) for u in m["imgs"]],"url":f"{SITE}/modeles/{m['slug']}.html"}
    return page(f"{full} : fiche technique et achat en France", f"{full} : {m['pitch']}", body, f"modeles/{m['slug']}.html", 1, ld)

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
    return page("Mentions légales — 79Bike France", "Mentions légales du site 79bike-france.com.", body, "mentions-legales.html", 0)

def main():
    os.makedirs(os.path.join(OUT, "modeles"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    open(os.path.join(OUT, "index.html"), "w").write(home())
    open(os.path.join(OUT, "mentions-legales.html"), "w").write(legal())
    for m in M:
        open(os.path.join(OUT, "modeles", m["slug"] + ".html"), "w").write(model(m))
    urls = [""] + [f"modeles/{m['slug']}.html" for m in M] + ["mentions-legales.html"]
    open(os.path.join(OUT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"  <url><loc>{SITE}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    print("ok", len(M), "modèles")

if __name__ == "__main__":
    main()
