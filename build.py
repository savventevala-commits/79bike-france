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
  imgs=["moto-electrique-noire-violet-79bike-l1eb_jpg.jpg?v=1780352681","moto-electrique-argent-violet-79bike-l1eb_jpg.jpg?v=1780352713",
        "moto-electrique-noire-jaune-79bike-l1eb_jpg.jpg?v=1780352714","moto-electrique-noire-rouge-79bike-l1eb_jpg.jpg?v=1780352714"]),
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

E = html.escape
def IU(u): return u if u.startswith("http") else CDN + u
LOGO = "https://79bike.com/cdn/shop/files/3_f8f27d92-c455-4565-a186-3fe73eff6633_x44@2x.png?v=1723309651"

def utm(url, content):
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}utm_source=79bike-france&utm_medium=referral&utm_campaign=site-vitrine&utm_content={content}"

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
<link rel="stylesheet" href="{r}assets/style.css">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
{ld}
</head>
<body>
<header class="top">
  <a class="brand" href="{r}index.html" aria-label="Accueil 79Bike France"><img class="logo" src="{LOGO}" alt="79Bike"><span class="fr">France</span></a>
  <nav>
    <a href="{r}index.html#gamme">La gamme</a>
    <a href="{r}index.html#choisir">Choisir</a>
    <a href="{r}index.html#acheter">Où acheter</a>
    <a class="btn sm" href="{utm(ROD + '/motos', 'header')}">Acheter</a>
  </nav>
</header>
<main>
{body}
</main>
<footer class="foot">
  <div class="wrap fcols">
    <div>
      <p class="brand small"><img class="logo" src="{LOGO}" alt="79Bike"><span class="fr">France</span></p>
      <p>Site d'information sur la gamme 79Bike en France, édité par <strong>Ride On Distribution</strong> (R.O.D GROUP SAS), distributeur officiel 79Bike pour la France, l'Espagne et le Portugal.</p>
    </div>
    <div>
      <p class="fh">Acheter &amp; services</p>
      <a href="{utm(ROD + '/motos', 'footer')}">Toutes les motos</a>
      <a href="{utm(ROD + '/pieces/79bike', 'footer')}">Pièces d'origine 79Bike</a>
      <a href="{utm(ROD + '/sav', 'footer')}">SAV &amp; atelier</a>
      <a href="{utm(ROD + '/b2b', 'footer')}">Espace professionnels</a>
    </div>
    <div>
      <p class="fh">Infos</p>
      <a href="{utm(ROD + '/contact', 'footer')}">Contact</a>
      <a href="{r}mentions-legales.html">Mentions légales</a>
    </div>
  </div>
  <p class="wrap legal">79Bike, Falcon, Lynx, Viper et Y-VOLT sont des marques de leur propriétaire. Caractéristiques annoncées par le constructeur, données à titre indicatif. Les modes off-road / terrain sont réservés aux terrains privés et circuits fermés.</p>
</footer>
</body>
</html>
"""

def card(m):
    return f"""<a class="card" href="modeles/{m['slug']}.html">
  <div class="cimg"><img src="{IU(m['imgs'][0])}" alt="{E(m.get('brand','79Bike'))} {E(m['name'])}" loading="lazy"></div>
  <div class="cbody"><span class="pill {'road' if 'route' in m['tag'] else ('perf' if 'perf' in m['tag'] else 'off')}">{E(m['tag'])}</span>
  <h3>{E(m.get('brand','79Bike'))} {E(m['name'])}</h3><p>{E(m['pitch'])}</p><span class="more">Découvrir →</span></div>
</a>"""

def spec(m, key):
    for k, v in m["specs"]:
        if k == key: return v
    return "—"

def home():
    cards = "\n".join(card(m) for m in M)
    rows = "".join(
        f"<tr><th><a href='modeles/{m['slug']}.html'>{E(m['name'])}</a></th><td>{E(m['tag'])}</td>"
        f"<td>{E(spec(m,'Moteur') if spec(m,'Moteur')!='—' else spec(m,'Mode off-road (terrain privé)'))}</td>"
        f"<td>{E(spec(m,'Batterie'))}</td><td>{E(spec(m,'Poids'))}</td></tr>" for m in M)
    body = f"""
<section class="hero">
  <img class="hbg" src="{IU(M[0]['imgs'][0])}" alt="">
  <div class="wrap htxt">
    <p class="kicker">Motos électriques tout-terrain &amp; homologuées</p>
    <h1>La gamme <span class="acc">79Bike</span> en France</h1>
    <p class="lead">Falcon, Lynx, Viper S et Y-VOLT Surge V : découvrez toutes les motos électriques de la gamme 79Bike, leurs caractéristiques et la version qui vous correspond, route ou terrain.</p>
    <div class="ctas"><a class="btn" href="#gamme">Voir la gamme</a>
    <a class="btn ghost" href="{utm(ROD + '/motos', 'hero')}">Acheter chez le distributeur officiel</a></div>
  </div>
</section>

<section class="band">
  <div class="wrap stats">
    <div><b>{len(M)}</b><span>modèles</span></div>
    <div><b>jusqu'à 35 kW</b><span>avec la Y-VOLT Surge V</span></div>
    <div><b>3 versions L1e-B</b><span>homologuées route</span></div>
    <div><b>dès 14 ans</b><span>avec le permis AM (L1e-B)</span></div>
  </div>
</section>

<section id="gamme" class="wrap sec">
  <h2>Toute la gamme 79Bike</h2>
  <p class="sub">Les familles Falcon et Lynx en version tout-terrain ou homologuée L1e-B, la Viper S pour débuter et la Y-VOLT Surge V pour la haute performance.</p>
  <div class="grid">{cards}</div>
</section>

<section id="choisir" class="wrap sec">
  <h2>Quelle 79Bike choisir ?</h2>
  <div class="two">
    <div class="box"><h3>Vous voulez rouler sur route</h3>
    <p>Choisissez une version <strong>homologuée L1e-B</strong> : Falcon Pro L1e-B, Falcon GT L1e-B ou Lynx L1e-B. Carte grise, plaque, assurance, et conduite <strong>dès 14 ans avec le permis AM</strong>, à 45 km/h. Le mode off-road reste disponible, uniquement sur terrain privé.</p></div>
    <div class="box"><h3>Vous roulez uniquement sur terrain</h3>
    <p>Les versions <strong>tout-terrain</strong> sont faites pour le cross, l'enduro et la balade sur terrain privé : la <strong>Falcon Lite</strong> pour débuter, la <strong>Falcon Pro Off-Road</strong> pour sa légèreté (59 kg), la <strong>Lynx</strong> pour son moteur central 12 kW et sa batterie 40 Ah, la <strong>Viper S</strong> pour les débutants et les ados, la <strong>Y-VOLT Surge V</strong> pour la très haute performance.</p></div>
  </div>
  <div class="tbl"><table>
    <thead><tr><th>Modèle</th><th>Usage</th><th>Puissance</th><th>Batterie</th><th>Poids</th></tr></thead>
    <tbody>{rows}</tbody></table></div>
</section>

<section id="acheter" class="wrap sec">
  <h2>Où acheter une 79Bike en France ?</h2>
  <div class="two">
    <div class="box hi"><h3>Particuliers</h3>
    <p>Les motos 79Bike sont vendues en France par <strong>Ride On Distribution</strong>, distributeur officiel : livraison depuis la France, garantie 2 ans (batterie 1 an), atelier SAV à Toulouse Sud (Le Cuing), essais sur rendez-vous et pièces d'origine.</p>
    <a class="btn" href="{utm(ROD + '/motos', 'acheter-particulier')}">Voir les prix et commander</a>
    <a class="btn ghost" href="{utm(ROD + '/contact', 'acheter-essai')}">Réserver un essai</a></div>
    <div class="box"><h3>Professionnels &amp; revendeurs</h3>
    <p>Vous êtes concessionnaire, magasin moto ou loueur et souhaitez intégrer le réseau 79Bike en France, en Espagne ou au Portugal ? Toutes les demandes professionnelles sont traitées par Ride On Distribution.</p>
    <a class="btn" href="{utm(ROD + '/b2b', 'acheter-b2b')}">Devenir revendeur</a></div>
  </div>
</section>
"""
    ld = {"@context":"https://schema.org","@type":"ItemList","name":"Gamme 79Bike",
          "itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{SITE}/modeles/{m['slug']}.html","name":f"{m.get('brand','79Bike')} {m['name']}"} for i,m in enumerate(M)]}
    return page("79Bike France — toute la gamme de motos électriques 79Bike",
                "Découvrez toute la gamme 79Bike en France : Falcon Pro, Falcon GT, Falcon Lite, Lynx, Viper S, Y-VOLT Surge V, en version tout-terrain ou homologuée L1e-B (permis AM dès 14 ans).",
                body, "", 0, ld)

def model(m):
    others = "".join(f"<a href='{o['slug']}.html'>{E(o.get('brand','79Bike'))} {E(o['name'])}</a>" for o in M if o is not m)
    specs = "".join(f"<tr><th>{E(k)}</th><td>{E(v)}</td></tr>" for k, v in m["specs"])
    gal = "".join(f"<img src='{IU(u)}' alt='{E(m.get('brand','79Bike'))} {E(m['name'])}, vue {i+1}' loading='lazy'>" for i, u in enumerate(m["imgs"][1:]))
    buy = utm(f"{ROD}/product/{m['handle']}", m["slug"]) if m.get("handle") else utm(ROD + "/contact", m["slug"] + "-prix")
    body = f"""
<section class="wrap mhead">
  <div class="mimg"><img src="{IU(m['imgs'][0])}" alt="{E(m.get('brand','79Bike'))} {E(m['name'])}"></div>
  <div class="mtxt">
    <p class="crumb"><a href="../index.html#gamme">Gamme 79Bike</a> / {E(m['fam'])}</p>
    <span class="pill {'road' if 'route' in m['tag'] else ('perf' if 'perf' in m['tag'] else 'off')}">{E(m['tag'])}</span>
    <h1>{E(m.get('brand','79Bike'))} {E(m['name'])}</h1>
    <p class="lead">{E(m['pitch'])}</p>
    <p class="usage">{E(m['usage'])}</p>
    <p><strong>Coloris :</strong> {E(m['colors'])}</p>
    <div class="ctas"><a class="btn" href="{buy}">Voir le prix et commander</a>
    <a class="btn ghost" href="{utm(ROD + '/contact', m['slug'] + '-essai')}">Demander un essai</a></div>
    <p class="note">Vente, livraison et garantie assurées par Ride On Distribution, distributeur officiel 79Bike.</p>
  </div>
</section>
<section class="wrap sec">
  <h2>Fiche technique</h2>
  <div class="tbl"><table class="specs"><tbody>{specs}</tbody></table></div>
  <p class="sub small">Caractéristiques annoncées par le constructeur. L'autonomie dépend du mode, du terrain et du poids du pilote.</p>
</section>
{f'<section class="wrap sec"><h2>Galerie</h2><div class="gal">{gal}</div></section>' if gal else ''}
<section class="wrap sec">
  <div class="box hi center"><h3>Prête à rouler en France</h3>
  <p>Livraison depuis la France, garantie 2 ans (batterie 1 an), atelier SAV et pièces d'origine chez Ride On Distribution.</p>
  <a class="btn" href="{buy}">Commander la {E(m['name'])}</a></div>
</section>
<section class="wrap sec others"><h2>Les autres 79Bike</h2><div class="olinks">{others}</div></section>
"""
    ld = {"@context":"https://schema.org","@type":"Product","name":f"{m.get('brand','79Bike')} {m['name']}","brand":{"@type":"Brand","name":"79Bike"},
          "description":m["pitch"],"image":[IU(u) for u in m["imgs"]],"url":f"{SITE}/modeles/{m['slug']}.html"}
    return page(f"{m.get('brand','79Bike')} {m['name']} — caractéristiques et achat en France",
                f"{m.get('brand','79Bike')} {m['name']} : {m['pitch']}", body, f"modeles/{m['slug']}.html", 1, ld)

def legal():
    body = f"""<section class="wrap sec prose">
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
