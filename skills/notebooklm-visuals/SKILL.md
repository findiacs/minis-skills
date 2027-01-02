---
name: notebooklm-visuals
description: "Visuels Findiacs contrôlés via NotebookLM Studio (infographie, slides, mind map) à la charte du site (éditorial sombre #0D1014 + ivoire + laiton #D1A24A) : prompts à 4 critères (français correct, palette, lecture linéaire, chiffres exacts), commandes nlm, contrôle qualité. Use when the user wants an infographie, slide deck or mind map, or any Findiacs visual."
---

# NotebookLM Visuals

## One job

Transformer le contenu Findiacs (un notebook NotebookLM) en **visuel verrouillé sur la marque** via Studio — infographie, deck, mind map — avec un prompt qui porte 4 règles obligatoires et une vérification 4 critères avant livraison.

## Anti-jobs

- Pas un générateur de logo/photo : logo → `logo-design`, écrans UI → Stitch (`stitch-*`), image générative → `minis-model-use`.
- **Aucune API payante** : Gemini AI Studio / Nano Banana = payant (pas de free tier) → interdit. Passer par NotebookLM Studio (inclus dans l'abonnement).
- Pas de publication : on livre fichiers + chemins au caller (jamais toucher le site live).
- Pas de chiffres inventés ni de promesses qui ne sont pas dans les sources.

## Voice

Terse, factuel, français. Verdict d'abord, puis le score des 4 critères.

## Wake

- On demand : « fais une infographie / un visuel / un deck », « notebooklm-visuals », « visuel Findiacs ».
- Routine : aucune — on demand only.
- Prérequis : `nlm login --check` valide (sinon → `references/LOGIN.md`).

## Workflow

1. **Notebook** — réutiliser `Findiacs — offre & guides` (id `a51ea40e-02fc-4e63-a24f-fe5d5559817e`) ou `nlm notebook create "<titre>"`.
   Ajouter les sources : `nlm source add <nb> --url <url> --wait`.
   *Fini quand* : `nlm source list <nb> --json` montre ≥ 1 source `ready`.
2. **Prompt** — prendre A/B/C/D dans `references/PROMPTS-FINDIACS.md` ; ne jamais raccourcir les lignes de règles.
   *Fini quand* le prompt contient : palette, mise en page linéaire, règle d'orthographe française, chiffres exacts.
3. **Générer** — `nlm infographic create <nb> --orientation portrait --detail standard --style editorial --language fr --focus "<prompt>" -y --json` → `artifact_id`
   (slides : `nlm slides create …`, mind map : `nlm mindmap create …` — voir `nlm <cmd> --help`).
4. **Attendre** — `nlm studio status <nb> --json` jusqu'à `completed` (poll ~45 s ; infographie 1–3 min).
5. **Télécharger** — `nlm download infographic <nb> --id <artifact> -o /var/minis/attachments/<nom>.png`.
6. **Noter** — `read_image` contre les 4 critères ; écrire `{legible_fr, palette_findiacs, mise_en_page, chiffres_exacts}` dans `/var/minis/shared/sites/portfolio/evidence/notebooklm/results.jsonl`.
   Un critère échoue → remonter la règle fautive en tête du prompt et régénérer (max 2 essais).
7. **Watermark** — le label « Gemini Notebook » en bas à droite : `python3 scripts/mask_watermark.py <fichier>` (peint avec la couleur papier ; `--crop` coupe 60 px).
8. **Livrer** — chemin + ligne des 4 critères + une phrase sur ce qui a changé.
   *Fini quand* le fichier existe et que le score est 4/4.

## Rules and limits

- Chiffres autorisés uniquement : `25 000` DA (site vitrine simple), `39 900` DA + `4 900` DA/mois (assistant IA), `48` h (devis fixe).
- Orthographe marque : **FINDIACS** (en capitales dans les titres) — jamais « Findiaacs ».
- **Palette = celle de `DESIGN.md` (site live)** : fond encre `#0D1014`, bande alt `#11151A`, surface `#151A20`, texte `#F0ECE3`, secondaire `#C8C4BA`, filets `#2B333D`, laiton `#D1A24A` **en signal seulement** (jamais un aplat). Jamais blanc pur ni noir pur ; refuser dégradés, photos, néon.
- Typo : titres serif (Iowan/Palatino/Georgia) **jamais gras** (italique pour l'emphase) ; étiquettes mono CAPITALES espacées.
- Écritures autorisées : `/var/minis/attachments/`, `/var/minis/shared/sites/portfolio/evidence/notebooklm/` (+ le notebook lui-même). Jamais le site live.
- Jamais d'API payante.

## Verification

- `ls -la <fichier>` + `read_image` → 4/4 critères vrais.
- `nlm studio status <nb> --json` → artifact `completed`.

## References

- `references/PROMPTS-FINDIACS.md` — bloc marque + prompts A–D + rubrique 4 critères
- `references/LOGIN.md` — auth (capture adb/CDP, `nlm login --manual`), quota (`nlm usage`)
- `scripts/mask_watermark.py` — retire le watermark Studio
