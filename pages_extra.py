
from parts import P, CATS, category, models, short, ref

def parts_page():
    by_slug = {m["slug"]: m for m in M}
    mbtns = "<button type='button' data-m='all' aria-pressed='true'>Tous les modèles</button>" + "".join(
        f"<button type='button' data-m='{m['slug']}' aria-pressed='false'><img src='../assets/img/cut-{m['slug']}.webp' alt=''><span>{E(m['name'])}</span></button>"
        for m in M if m["slug"] != "y-volt-surge-v")
    cbtns = "<button type='button' data-c='all' aria-pressed='true'>Toutes</button>" + "".join(
        f"<button type='button' data-c='{k}' aria-pressed='false'>{E(n)}</button>" for k, n, _ in CATS)
    cards = []
    # Entretien courant en premier, sans préjuger du stock ni de la popularité.
    maintenance_handles = (
        "79bike-brake-pads", "79bike-inner-tube", "79bike-outer-tire",
        "79bike-chain", "79bike-rear-sprocket", "79bike-falcon-pro-gt-motor-belt-for-replacement",
        "79bike-front-and-rear-brake-disc", "79bike-brake-hose",
    )
    rank = {handle: i for i, handle in enumerate(maintenance_handles)}
    ordered = sorted(P, key=lambda item: rank.get(item[1], len(rank)))
    for title, handle, img in ordered:
        ms = models(title)
        names = "Toute la gamme" if ms == ["all"] else ", ".join(dict.fromkeys(by_slug[s]["name"] for s in ms if s in by_slug))
        r = ref(title)
        cards.append(f"""<article class="part" data-models="{' '.join(ms)}" data-cat="{category(title)}" data-search="{E(' '.join([title, names, handle, r]))}">
  <div class="pimg"><img src="{CDN}{img}&width=500" alt="{E(short(title))}" loading="lazy"></div>
  <div class="pbody">
    <h3>{E(short(title))}</h3>
    <p class="pfit">{E(names)}</p>
    {f'<p class="pref">Réf. {E(r)}</p>' if r else ''}
    <a class="btn sm" href="{utm(ROD + '/product/' + handle, 'piece-' + handle)}">Voir le prix et la disponibilité</a>
  </div>
</article>""")
    body = f"""
<section class="phead">
  <h1>Pièces d'origine 79Bike</h1>
  <p>Trouvez votre pièce d'origine par modèle, nom ou référence constructeur. Consultez le prix et la disponibilité à jour chez Ride On Distribution, distributeur officiel.</p>
</section>
<section class="pfind">
  <h2 class="step">1. Votre moto</h2>
  <div class="mpick" role="group" aria-label="Choisir votre moto">{mbtns}</div>
  <h2 class="step">2. Type de pièce</h2>
  <div class="cpick" role="group" aria-label="Choisir le type de pièce">{cbtns}</div>
  <div class="psearch">
    <label for="part-search">Recherche par nom de pièce ou référence constructeur</label>
    <div><input id="part-search" type="search" placeholder="Ex. plaquettes, DMPEC0601" autocomplete="off">
    <button id="part-reset" type="button" class="btn ghost sm">Réinitialiser</button></div>
  </div>
  <p class="pcount" aria-live="polite"></p>
  <div class="pgrid">{''.join(cards)}</div>
  <div class="pempty" hidden>
    <h3>Aucune pièce ne correspond à ces critères</h3>
    <p>Essayez une autre référence ou réinitialisez les filtres. Vous pouvez aussi demander conseil à Ride On Distribution en indiquant votre modèle.</p>
    <a class="btn" href="{utm(ROD + '/contact', 'piece-introuvable')}">Demander une pièce</a>
  </div>
  <div class="phelp">
    <div><h3>Vous ne trouvez pas votre pièce&nbsp;?</h3><p>Envoyez le modèle de votre moto et une photo de la pièce&nbsp;: Ride On Distribution vous répond avec la bonne référence.</p></div>
    <a class="btn" href="{utm(ROD + '/contact', 'piece-aide')}">Demander une pièce</a>
  </div>
</section>
<script>
(function(){{
  var m='all',c='all',parts=[].slice.call(document.querySelectorAll('.part')),cnt=document.querySelector('.pcount'),empty=document.querySelector('.pempty'),search=document.querySelector('#part-search'),reset=document.querySelector('#part-reset');
  function norm(s){{return s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').trim();}}
  function apply(){{
    var n=0,tokens=norm(search.value).split(/\\s+/).filter(Boolean);
    parts.forEach(function(p){{
      var ms=p.dataset.models.split(' '),haystack=norm(p.dataset.search||'');
      var ok=(m==='all'||ms.indexOf(m)>-1||ms.indexOf('all')>-1)&&(c==='all'||p.dataset.cat===c)&&tokens.every(function(t){{return haystack.indexOf(t)>-1;}});
      p.hidden=!ok;if(ok)n++;
    }});
    cnt.textContent=n+(n===1?' pièce':' pièces');empty.hidden=n>0;
  }}
  function bind(sel,attr,set){{var b=[].slice.call(document.querySelectorAll(sel));
    b.forEach(function(x){{x.addEventListener('click',function(){{b.forEach(function(y){{y.setAttribute('aria-pressed',y===x)}});set(x.dataset[attr]);apply();
      if(attr==='m')history.replaceState(null,'',x.dataset.m==='all'?location.pathname:'#'+x.dataset.m);}})}});return b;}}
  var mb=bind('.mpick button','m',function(v){{m=v}}),cb=bind('.cpick button','c',function(v){{c=v}});
  search.addEventListener('input',apply);
  reset.addEventListener('click',function(){{
    search.value='';
    mb[0].click();cb[0].click();
    search.focus();
  }});
  var h=location.hash.slice(1);if(h){{mb.forEach(function(x){{if(x.dataset.m===h)x.click()}})}}
  apply();
}})();
</script>
"""
    return page("Pièces détachées 79Bike : Falcon, Lynx, Viper S", "Trouvez vos pièces d'origine 79Bike par moto et référence : freins, transmission, batterie, suspensions et roues. Achat chez Ride On Distribution.", body, "pieces/", 1, None, "sub")

GUIDES = [
 ("avant-sortie", "Contrôles avant chaque sortie", "Les contrôles demandés par le manuel 79Bike avant de rouler. Cinq minutes qui évitent la plupart des pannes et des chutes.",
  ["Pneus : pression entre 1,5 et 2,3 kg, contrôlée à froid au manomètre. Plus basse pour l'adhérence en tout-terrain, 2,3 kg (valeur du manuel 79Bike) sur route et sol dur. Aucune coupure, aucun clou ni caillou planté.",
   "Rayons : aucun rayon desserré. Si besoin, resserrez-les entre 4 et 6 N·m.",
   "Freins : avant et arrière freinent normalement et les durites ne sont pas abîmées.",
   "Chaîne : elle doit garder 1 à 2 cm de jeu. Si elle accroche, nettoyez le sable et graissez-la.",
   "Accélérateur : il tourne sans à-coup et revient vite en position.",
   "Guidon, roues et axes : rien ne bouge, rien ne vibre.",
   "Fourche : tubes plongeurs propres, sans saleté ni fuite d'huile.",
   "Batterie : charge suffisante pour votre sortie. Sur une version L1e-B, contrôlez aussi les feux, les clignotants et le klaxon, moto en mode route."],
  None, ["79bike-outer-tire", "79bike-brake-pads", "79bike-chain"]),
 ("calendrier", "Calendrier d'entretien", "Les intervalles indiqués dans les manuels 79Bike. Après une sortie tout-terrain intense, faites un contrôle complet sans attendre l'échéance.",
  ["Premier contrôle entre 10 et 300 km : tension de chaîne, rayons, jeu de direction, serrage du guidon, réglage et étanchéité des suspensions.",
   "Tous les 300 km ou chaque mois : serrage de toute la moto, tension de chaîne (et courroie sur Falcon Pro et GT), moteur, roues, freins, rayons.",
   "Tous les 1 000 km ou tous les 3 mois : mêmes contrôles, plus le circuit haute intensité.",
   "Tous les 2 000 km ou tous les 6 mois : entretien des amortisseurs avant et arrière, et du liquide de frein.",
   "Fourche : nettoyage et contrôle à chaque sortie, entretien après 50 heures, révision complète toutes les 100 heures ou chaque année.",
   "Pièces d'usure : plaquettes à changer sous 0,5 mm de garniture (vers 1,5 mm en atelier) ; disques sous 1,5 mm d'épaisseur ; pneus quand les crampons ont perdu les 2/3 de leur hauteur."],
  "Faites ces contrôles moto éteinte : le manuel interdit toute intervention sous tension.",
  ["79bike-brake-pads", "79bike-outer-tire", "79bike-chain"]),
 ("batterie", "Batterie : charger et stocker", "La batterie est la pièce la plus chère de la moto. Voici les règles du constructeur.",
  ["Chargez uniquement avec le chargeur d'origine, entre 0 et 35 °C, dans un endroit sec et aéré, sans rien poser sur le chargeur.",
   "Ne chargez jamais sous 0 °C : attendez que la batterie revienne à température ambiante.",
   "Ne laissez pas le chargeur branché sur le secteur plus de 6 heures, même s'il coupe tout seul en fin de charge.",
   "Stockage longue durée : gardez la batterie entre 50 et 70 %, rechargez-la au moins une fois par mois, et rangez-la à l'intérieur, au-dessus de 0 °C.",
   "Évitez de descendre régulièrement sous 10 % de charge.",
   "Si la moto ne roule pas pendant plus d'un mois, coupez l'interrupteur de la batterie et refermez le cache de la prise de charge.",
   "Odeur anormale, chaleur excessive ou charge qui n'aboutit jamais : arrêtez la charge et faites contrôler la moto."],
  "N'ouvrez jamais le pack batterie : c'est du 72 V. Le démontage est interdit par le constructeur et fait perdre la garantie. Une batterie abîmée se rapporte au distributeur.",
  ["79bike-charger", "79bike-72v-35ah-battery", "79bike-72v-40ah-battery"]),
 ("freins", "Freins : plaquettes et réglage", "Des plaquettes usées allongent le freinage et abîment les disques.",
  ["Plaquettes : le manuel impose de les changer sous 0,5 mm de garniture. En atelier, nous les changeons plus tôt, vers 1,5 mm. Remplacez toujours la paire d'un même étrier.",
   "Disques : à changer sous 1,5 mm d'épaisseur.",
   "Garde au levier : 15 à 30 mm sur la Falcon Pro, la Falcon GT et la Lynx (selon leurs manuels). Réglez-la si elle sort de cette plage.",
   "Gardez disques et étriers propres : la boue, le sable et surtout l'huile réduisent fortement le freinage.",
   "Après un remontage, pompez plusieurs fois le levier avant de rouler, puis testez chaque frein séparément à basse vitesse, sur un sol sec et plat.",
   "Liquide de frein : DOT 4 sur les maîtres-cylindres 79Bike, à entretenir tous les 6 mois."],
  "Si le freinage reste faible après nettoyage des disques, ou si le levier devient spongieux, ne roulez pas : la purge et le remplacement d'un étrier ou d'une durite se font en atelier.",
  ["79bike-brake-pads", "79bike-front-and-rear-brake-disc", "79bike-maitre-cylindre-frein"]),
 ("chaine", "Chaîne, courroie ou pignons, et roues", "Une transmission bien réglée roule en silence et dure plus longtemps.",
  ["Tension de chaîne : 10 à 20 mm de débattement de haut en bas.",
   "Nettoyez la chaîne quand elle est pleine de boue ou de sable, puis graissez-la et essuyez l'excédent.",
   "Courroie (Falcon Pro et GT) : réglée en usine, ne la retendez pas vous-même. Un léger bruit sur une courroie neuve est normal ; un peu de cire sur les flancs l'atténue.",
   "Lynx : pas de courroie, mais des pignons dans l'huile. Une vidange est à faire : demandez à l'atelier l'huile, la quantité et l'intervalle prévus pour votre version.",
   "Couples de serrage recommandés : 30 N·m pour l'axe central, 40 N·m pour l'écrou d'axe arrière. L'axe avant dépend de la fourche.",
   "Remplacez chaîne et couronne ensemble quand les dents de la couronne deviennent pointues ou crochues."],
  None, ["79bike-chain", "79bike-rear-sprocket", "79bike-falcon-pro-gt-motor-belt-for-replacement"]),
 ("lavage", "Lavage et eau", "Une moto électrique se lave, mais avec quelques précautions.",
  ["Retirez la batterie avant de laver la moto, comme le demande le manuel de la Falcon GT.",
   "N'utilisez pas de nettoyeur haute pression sur la batterie ni sur les pièces électriques.",
   "Ne traversez pas de passage d'eau plus profond que le centre des roues (20 cm conseillés au maximum).",
   "Séchez la moto, graissez la chaîne, et ne chargez que lorsque la moto et la prise de charge sont sèches."],
  None, ["79bike-chain"]),
]

CODES = [("E02","Défaut d'accélérateur"),("E03","Défaut de communication"),("E04","Protection contre la surintensité"),
         ("E05","Sous-tension (batterie trop basse)"),("E06","Surtension"),("E07","Défaut du capteur moteur"),("E08","Protection rotor bloqué (Falcon Pro)")]

MANUALS = [("Falcon Pro","manuel-79bike-falcon-pro.pdf","19 pages, 14 Mo"),("Falcon GT","manuel-79bike-falcon-gt.pdf","28 pages, 6 Mo"),("Lynx","manuel-79bike-lynx.pdf","15 pages, 12 Mo")]

def maint_page():
    idx = {h: (t, img) for t, h, img in P}
    nav = "".join(f"<a href='#{g[0]}'>{E(g[1])}</a>" for g in GUIDES) + "<a href='#codes'>Codes défaut</a><a href='#manuels'>Manuels PDF</a>"
    blocks = []
    for gid, title, lead, steps, warn, prods in GUIDES:
        lis = "".join(f"<li>{E(s)}</li>" for s in steps)
        pr = "".join(f"<a class='mini' href='{utm(ROD + '/product/' + h, 'entretien-' + gid)}'><img src='{CDN}{idx[h][1]}&width=240' alt='' loading='lazy'><span>{E(short(idx[h][0]))}</span></a>" for h in prods if h in idx)
        blocks.append(f"""<article class="guide" id="{gid}">
  <h2>{E(title)}</h2>
  <p class="glead">{E(lead)}</p>
  <ol>{lis}</ol>
  {f'<p class="warn">{E(warn)}</p>' if warn else ''}
  {f'<div class="gparts"><p>Pièces utiles</p><div>{pr}</div></div>' if pr else ''}
</article>""")
    body = f"""
<section class="phead">
  <h1>Entretien 79Bike</h1>
  <p>Les gestes et les réglages officiels pour garder votre 79Bike fiable, d'après les manuels constructeur&nbsp;: contrôles, calendrier d'entretien, batterie, freins, chaîne, codes défaut. Pour tout ce qui touche à la sécurité ou au 72&nbsp;V, l'atelier Ride On Distribution s'en charge.</p>
</section>
<div class="gwrap">
  <nav class="gnav" aria-label="Guides">{nav}<a class="btn sm" href="{utm(ROD + '/sav', 'entretien-nav')}">Atelier SAV</a></nav>
  <div class="glist">{''.join(blocks)}
    <article class="guide" id="codes">
      <h2>Codes défaut au tableau de bord</h2>
      <p class="glead">Codes affichés par l'écran des 79Bike, d'après les manuels constructeur.</p>
      <table class="codes"><tbody>{''.join(f"<tr><th scope='row'>{c}</th><td>{E(d)}</td></tr>" for c, d in CODES)}</tbody></table>
      <p class="glead" style="margin-top:18px">Ce n'est pas une panne&nbsp;: la moto réduit d'elle-même sa puissance quand la batterie est faible (sous 15&nbsp;% environ) ou quand le moteur ou le contrôleur chauffe trop. Laissez refroidir ou rechargez.</p>
      <p class="warn">Un code qui revient après redémarrage&nbsp;: arrêtez de rouler et contactez l'atelier. N'ouvrez ni la batterie, ni le contrôleur, ni le moteur, sous peine de perdre la garantie.</p>
    </article>
    <article class="guide" id="manuels">
      <h2>Manuels d'utilisation officiels</h2>
      <p class="glead">Les manuels constructeur 79Bike, en anglais, au format PDF.</p>
      <div class="mans">{''.join(f"<a class='man' href='../manuels/{f}' download><strong>Manuel 79Bike {n}</strong><span>PDF, {s}</span></a>" for n, f, s in MANUALS)}</div>
    </article>
    <div class="phelp">
      <div><h3>Une révision ou une réparation&nbsp;?</h3><p>L'atelier Ride On Distribution à Le Cuing (Toulouse Sud) entretient et répare les 79Bike avec des pièces d'origine.</p></div>
      <a class="btn" href="{utm(ROD + '/sav', 'entretien-atelier')}">Contacter l'atelier</a>
    </div>
  </div>
</div>
"""
    ld = {"@context":"https://schema.org","@type":"ItemList","name":"Guides d'entretien 79Bike",
          "itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{SITE}/entretien/#{g[0]}","name":g[1]} for i,g in enumerate(GUIDES)]}
    return page("Entretien 79Bike : batterie, freins, chaîne, lavage", "Guides d'entretien pour motos électriques 79Bike : contrôles avant sortie, charge et stockage de la batterie, plaquettes de frein, chaîne, lavage.", body, "entretien/", 1, ld, "sub")
