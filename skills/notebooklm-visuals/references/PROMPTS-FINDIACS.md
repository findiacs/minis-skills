# Prompts NotebookLM — visuels Findiacs (charte du site)

But : des visuels **contrôlés** et **à la marque Findiacs** via NotebookLM Studio (infographic / slides / mind map),
avec les règles strictes d'`autoresearch-diagrams` (lisible, palette, mise en page, chiffres).

## La marque — depuis `DESIGN.md` (findiacs.biz.id, mesuré sur le site live)

- **Palette (éditorial sombre)** : fond encre `#0D1014` · bande alternée `#11151A` · surface `#151A20` ·
  texte ivoire `#F0ECE3` · texte secondaire `#C8C4BA` · **filets `#2B333D`** · **accent laiton `#D1A24A`**
  (signal seulement — jamais un aplat de fond ; un seul élément plein par vue) · highlight `#E2B661`.
- **Jamais** de blanc pur ni de noir pur. Pas de dégradé, pas de photo, pas de néon, pas de 3D.
- **Typographie** : titres en serif éditorial (Iowan Old Style / Palatino / Georgia), **jamais en gras** —
  l'italique marque l'emphase ; petites étiquettes en **mono CAPITALES espacées** ; le corps en sans.
- **Style** : publication sérieuse qui livre du logiciel (éditorial, hachures à la plume, icônes dans cadres arrondis).
- **Phrase de marque** : « Des outils qui marchent quand le réseau tombe. » — sans point d'exclamation.
- **Chiffres autorisés uniquement** : `25 000` DA (site vitrine simple) · `39 900` DA puis `4 900` DA/mois
  (assistant IA) · `48` h (devis fixe). Toute autre valeur est interdite.
- **Orthographe** : le nom s'écrit **FINDIACS** en titre (Findiacs dans une phrase). Jamais « Findiaacs ».

## Les 4 critères (à vérifier sur l'image après génération)

1. `lisible_fr` — tout le texte est lisible et **correctement orthographié en français** (FINDIACS compris).
2. `palette_findiacs` — encre `#0D1014` + ivoire `#F0ECE3` + laiton `#D1A24A` en signal seulement + filets `#2B333D` ; aucun blanc pur, aucune autre couleur.
3. `mise_en_page` — une seule direction de lecture (haut → bas), 3 blocs max, pas de branches.
4. `chiffres_exacts` — seuls les chiffres autorisés apparaissent : `25 000`, `39 900`, `4 900`, `48`.

## Prompt A — infographie « carte mémo » (orientation portrait, style `editorial`, langue `fr`)

```
CARTE MÉMO FINDIACS — ÉDITION ENCRE.
Crée une infographie éditoriale sombre en français pour Findiacs, studio web à Alger.
Charte imposée (celle de findiacs.biz.id) : fond encre profonde #0D1014, texte ivoire #F0ECE3, accent laiton #D1A24A utilisé comme signal seulement (filets, petits mots-clés, jamais un aplat), filets fins #2B333D. Interdits : blanc pur, noir pur, dégradés, photos, néon, autres couleurs.
Titres en serif éditorial (Iowan Old Style / Palatino / Georgia), jamais en gras — l'italique marque l'emphase ; petites étiquettes en mono CAPITALES espacées.
Titre en haut : FINDIACS, puis la phrase « Des outils qui marchent quand le réseau tombe. »
Disposition STRICTEMENT linéaire, du haut vers le bas, en 3 blocs séparés par un filet :
(1) OUTILS GRATUITS — Carnet DZ, Clé CCP & RIP, Métré & Devis BTP ;
(2) SERVICES — Site vitrine simple 25 000 DA ; Assistant IA commerce 39 900 DA puis 4 900 DA par mois ;
(3) clôture : « Devis fixe sous 48 h. »
Règles de texte : tout en français, chaque mot correctement orthographié, exactement ces chiffres (25 000, 39 900, 4 900, 48), aucun autre chiffre, aucune étape numérotée, aucun texte inventé.
Style : illustration à la plume, hachures, carnet de croquis éditorial sombre ; icônes simples dans des cadres arrondis ; pas de photoréalisme, pas de 3D.
```

Commande :
```sh
nlm infographic create <notebook> --orientation portrait --detail standard --style editorial --language fr --focus "<prompt A>" -y --json
```

## Prompt B — une infographie par guide (focus court, 1 question = 1 visuel)

```
UN SEUL SUJET : « <QUESTION DU GUIDE> ».
Réponse en 3 chiffres ou 3 points maximum, chacun avec une icône simple à la plume.
Charte findiacs.biz.id : fond encre #0D1014, texte ivoire #F0ECE3, accent laiton #D1A24A en signal seulement, filets #2B333D.
Français correct, aucun autre chiffre que ceux de la source. Mise en page verticale en une colonne. Signe FINDIACS en bas.
```

## Prompt C — deck de slides (nlm slides create … --focus)

```
DECK FINDIACS — 5 diapositives, français, ton direct.
Diapo 1 : FINDIACS + « Des outils qui marchent quand le réseau tombe. »
Diapo 2 : les 3 outils gratuits (Carnet DZ, Clé CCP & RIP, Métré & Devis BTP).
Diapo 3 : Site vitrine simple — 25 000 DA.
Diapo 4 : Assistant IA commerce — 39 900 DA + 4 900 DA/mois.
Diapo 5 : « Devis fixe sous 48 h. » + contact.
Charte findiacs.biz.id : fond encre #0D1014, texte ivoire #F0ECE3, laiton #D1A24A en signal seulement ; titres serif, jamais gras ; une idée par diapo, pas de paragraphe.
```

## Prompt D — mind map (nlm mindmap create …)

```
Carte mentale FINDIACS : racine « Findiacs » → 2 branches « Outils gratuits » (Carnet DZ, Clé CCP & RIP, Métré & Devis BTP)
et « Services » (Site vitrine 25 000 DA, Assistant IA 39 900 DA + 4 900 DA/mois) → 1 feuille par produit, 2-3 mots max par feuille.
Français uniquement, aucun autre chiffre. Fond encre #0D1014, texte ivoire, laiton en signal.
```

## Après chaque génération

- Télécharger (`nlm download infographic <nb> --id <artifact> -o …`), regarder l'image (`read_image`), noter les 4 critères (true/false).
- Un critère échoue : réécrire la phrase fautive **en tête** du prompt (la règle la plus haute gagne) et régénérer (max 2).
- Watermark « Gemini Notebook » (bas-droite) : `scripts/mask_watermark.py <fichier>` du skill `notebooklm-visuals`.
