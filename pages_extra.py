
from parts import P, CATS, category, models, short, ref

def parts_page():
    by_slug = {m["slug"]: m for m in M}
    mbtns = "<button type='button' data-m='all' aria-pressed='true'>Tous les modèles</button>" + "".join(
        f"<button type='button' data-m='{m['slug']}' aria-pressed='false'><img src='../assets/img/cut-{m['slug']}.webp' alt=''><span>{E(m['name'])}</span></button>"
        for m in M if m["slug"] != "y-volt-surge-v")
    cbtns = "<button type='button' data-c='all' aria-pressed='true'>Toutes</button>" + "".join(
        f"<button type='button' data-c='{k}' aria-pressed='false'>{E(n)}</button>" for k, n, _ in CATS)
    cards = []
    for title, handle, img in P:
        ms = models(title)
        names = "Toute la gamme" if ms == ["all"] else ", ".join(dict.fromkeys(by_slug[s]["name"] for s in ms if s in by_slug))
        r = ref(title)
        cards.append(f"""<article class="part" data-models="{' '.join(ms)}" data-cat="{category(title)}">
  <div class="pimg"><img src="{CDN}{img}&width=500" alt="{E(short(title))}" loading="lazy"></div>
  <div class="pbody">
    <h3>{E(short(title))}</h3>
    <p class="pfit">{E(names)}</p>
    {f'<p class="pref">Réf. {E(r)}</p>' if r else ''}
    <a class="btn sm" href="{utm(ROD + '/product/' + handle, 'piece-' + handle)}">Acheter chez Ride On Distribution</a>
  </div>
</article>""")
    body = f"""
<section class="phead">
  <h1>Pièces d'origine 79Bike</h1>
  <p>Choisissez votre moto, puis la famille de pièces. Toutes les pièces sont d'origine 79Bike et s'achètent chez Ride On Distribution, distributeur officiel, avec expédition depuis la France.</p>
</section>
<section class="pfind">
  <h2 class="step">1. Votre moto</h2>
  <div class="mpick" role="group" aria-label="Choisir votre moto">{mbtns}</div>
  <h2 class="step">2. Type de pièce</h2>
  <div class="cpick" role="group" aria-label="Choisir le type de pièce">{cbtns}</div>
  <p class="pcount" aria-live="polite"></p>
  <div class="pgrid">{''.join(cards)}</div>
  <div class="pempty" hidden>
    <h3>Aucune pièce de ce type en ligne pour ce modèle</h3>
    <p>Ride On Distribution peut la commander pour vous. Indiquez votre modèle et la pièce recherchée.</p>
    <a class="btn" href="{utm(ROD + '/contact', 'piece-introuvable')}">Demander une pièce</a>
  </div>
  <div class="phelp">
    <div><h3>Vous ne trouvez pas votre pièce&nbsp;?</h3><p>Envoyez le modèle de votre moto et une photo de la pièce&nbsp;: Ride On Distribution vous répond avec la bonne référence.</p></div>
    <a class="btn" href="{utm(ROD + '/contact', 'piece-aide')}">Demander une pièce</a>
  </div>
</section>
<script>
(function(){{
  var m='all',c='all',parts=[].slice.call(document.querySelectorAll('.part')),cnt=document.querySelector('.pcount'),empty=document.querySelector('.pempty');
  function apply(){{
    var n=0;
    parts.forEach(function(p){{var ms=p.dataset.models.split(' ');
      var ok=(m==='all'||ms.indexOf(m)>-1||ms.indexOf('all')>-1)&&(c==='all'||p.dataset.cat===c);p.hidden=!ok;if(ok)n++;}});
    cnt.textContent=n+(n>1?' pièces':' pièce');empty.hidden=n>0;
  }}
  function bind(sel,attr,set){{var b=[].slice.call(document.querySelectorAll(sel));
    b.forEach(function(x){{x.addEventListener('click',function(){{b.forEach(function(y){{y.setAttribute('aria-pressed',y===x)}});set(x.dataset[attr]);apply();
      if(attr==='m')history.replaceState(null,'',x.dataset.m==='all'?location.pathname:'#'+x.dataset.m);}})}});return b;}}
  var mb=bind('.mpick button','m',function(v){{m=v}});bind('.cpick button','c',function(v){{c=v}});
  var h=location.hash.slice(1);if(h){{mb.forEach(function(x){{if(x.dataset.m===h)x.click()}})}}
  apply();
}})();
</script>
"""
    return page("Pièces d'origine 79Bike : trouver sa pièce par modèle", "Pièces détachées d'origine 79Bike pour Falcon Pro, Falcon GT, Falcon Lite, Lynx et Viper S : freinage, transmission, batterie, suspensions, roues. Achat chez Ride On Distribution.", body, "pieces/", 1, None, "sub")

GUIDES = [
 ("avant-sortie", "Contrôles avant chaque sortie", "5 minutes avant de rouler évitent la plupart des pannes et des chutes.",
  ["Batterie chargée et bien verrouillée dans son logement.",
   "Freins : les deux leviers sont fermes, sans course molle, et la moto ne roule pas leviers serrés.",
   "Pneus : pression contrôlée à froid, pas de coupure ni de déformation.",
   "Chaîne : ni sèche ni trop détendue, pas de maillon raide.",
   "Serrages : guidon, roues et axes ne bougent pas.",
   "Version homologuée L1e-B : phare, feu arrière, clignotants et klaxon fonctionnent, moto en mode route."],
  None, ["79bike-brake-pads", "79bike-outer-tire", "79bike-chain"]),
 ("batterie", "Batterie : charger et stocker", "La batterie est la pièce la plus chère de la moto. Ces réflexes allongent sa durée de vie.",
  ["Utilisez uniquement le chargeur d'origine.",
   "Ne chargez pas sous 0 °C, ni juste après un roulage à pleine puissance : laissez la batterie refroidir environ 30 minutes.",
   "Pour un stockage de plusieurs semaines, laissez la batterie entre 40 et 60 % et contrôlez son niveau une fois par mois.",
   "Évitez de la laisser longtemps à 100 % ou complètement vide.",
   "Rangez la moto au sec, à l'abri du gel et de la forte chaleur."],
  "N'ouvrez jamais le pack batterie : c'est du 72 V, dangereux même moto éteinte. Toute intervention se fait en atelier.",
  ["79bike-charger", "79bike-72v-35ah-battery", "79bike-72v-40ah-battery"]),
 ("freins", "Freins : contrôler et changer les plaquettes", "Des plaquettes usées allongent le freinage et abîment les disques.",
  ["Regardez l'épaisseur de garniture sur chaque plaquette, à travers l'étrier. Quand elle devient très fine ou inégale, remplacez la paire.",
   "Changez toujours les plaquettes par paire sur un même étrier.",
   "Après le remontage, pompez plusieurs fois le levier avant de rouler, pour remettre les pistons en contact.",
   "Rodez les plaquettes neuves par quelques freinages progressifs, à basse vitesse, sur un endroit dégagé.",
   "Liquide de frein : DOT 4 sur les maîtres-cylindres 79Bike. Un levier spongieux signale une purge à faire."],
  "La purge des freins et le remplacement d'un étrier ou d'une durite touchent directement à votre sécurité. En cas de doute, confiez-les à l'atelier.",
  ["79bike-brake-pads", "79bike-front-and-rear-brake-disc", "79bike-maitre-cylindre-frein"]),
 ("chaine", "Chaîne : nettoyer, graisser, régler", "Une chaîne entretenue roule en silence et use moins la couronne.",
  ["Nettoyez la chaîne quand elle est encrassée de boue ou de sable, avec un dégraissant adapté et une brosse douce.",
   "Graissez-la après chaque lavage et après une sortie sous la pluie, puis essuyez l'excédent.",
   "Contrôlez sa tension, moto sur béquille : elle ne doit être ni tendue comme une corde, ni pendre vers le bras oscillant.",
   "Remplacez la chaîne et la couronne ensemble quand les dents de la couronne sont pointues ou crochues."],
  None, ["79bike-chain", "79bike-rear-sprocket", "79bike-chain-guard-for-replacement"]),
 ("lavage", "Laver sa moto électrique", "Une moto électrique se lave, mais pas n'importe comment.",
  ["Lavez à l'eau claire et à l'éponge, ou avec un jet à faible pression.",
   "Ne dirigez jamais un nettoyeur haute pression vers les connecteurs, l'écran, le contrôleur, le moteur ou les roulements.",
   "Séchez la moto, puis graissez la chaîne.",
   "Rechargez seulement quand la moto et la prise de charge sont sèches."],
  None, ["79bike-chain"]),
]

def maint_page():
    idx = {h: (t, img) for t, h, img in P}
    nav = "".join(f"<a href='#{g[0]}'>{E(g[1])}</a>" for g in GUIDES)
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
  <p>Les gestes simples pour garder votre 79Bike fiable&nbsp;: contrôles, batterie, freins, chaîne et lavage. Pour tout ce qui touche à la sécurité ou au 72&nbsp;V, l'atelier Ride On Distribution s'en charge.</p>
</section>
<div class="gwrap">
  <nav class="gnav" aria-label="Guides">{nav}<a class="btn sm" href="{utm(ROD + '/sav', 'entretien-nav')}">Atelier SAV</a></nav>
  <div class="glist">{''.join(blocks)}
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
