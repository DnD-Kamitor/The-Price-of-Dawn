# SCRUM-bord: The Price of Dawn (D&D, publicatie spelerswiki)

Aangemaakt 6 dec 2026 door swarm games-koor-bedrijf (golf2). Lokaal, niet committen (repo is PUBLIC).
Regels: INVEST, elke taak een test en een demo, KLAAR alleen met uitgevoerde test en bewijs.
Aanleiding: het risico "GM-tekst staat soms in een publieke repo" (prior art E1/E2/E4).

## E1: Spelerswiki zonder GM-tekst (Quartz-proef)

| ID | Taak | Wie | Test | Demo | Status | Bewijs |
|---|---|---|---|---|---|---|
| E1.1 | Proef: Quartz 5.5 (MIT) bouwt een wiki uit een kopie van echte vaultbestanden, met `private/` buiten de publicatie | Claude | In de gebouwde site staat geen enkele zin uit de GM-bestanden (grep op 4 zinnen = 0) EN een negatieve controle (zelfde GM-bestand buiten `private/`) toont dat de grep wel kan aanslaan (> 0) | (statische site; golf2-map is opgeruimd, opnieuw te maken met de stappen in Bewijs) | KLAAR (voor de proef) | 6 dec 2026. `git clone --depth 1 jackyzha0/quartz` → `~/sandbox/golf2/dnd/quartz`; `npm ci` 380 pakketten in 9 s; `quartz.config.yaml` = meegeleverde template `ttrpg` (ignorePatterns bevat `private`). Vault-kopie: `spelers/setting.md`, `spelers/characters.md` + `private/plot-overview.md`, `private/gm-tools.md` (echte bestanden uit deze map). `npx quartz build -d vault -o public` → "Found 3 input files", "Emitted 180 files" (de 2 GM-bestanden gefilterd). `grep -rlE "Ten people are carrying the sun\|Who gets to decide what someone\|GM Toolkit\|Living World System" public` → **0**. Spelerstekst ("Twilight City") staat wel in `public/spelers/setting.html`. Negatieve controle (`vault-control`, plot-overview in `spelers/`): grep → **3** bestanden. |
| E1.2 | Voor echt: welke mappen/bestanden zijn GM-only? Een vaste regel (map `private/` of `publish: true` in de frontmatter via de plugin explicit-publish) kiezen | Chris (besluit) | Elk bestand in de repo is "speler" of "GM"; lijst klopt met de proef | lijst tonen | TODO | In de proef was de scheiding handmatig (bestanden gekopieerd). In deze repo staan GM- en spelerstekst door elkaar (bv. `plot-overview.md` = "GM reference. Not for players."). |
| E1.3 | Quartz naast of in plaats van de bestaande Quarto-site (`docs/`, GitHub Pages)? | Chris (besluit) | keuze genoteerd | - | TODO | Beide bestaan nu; niet getest of Quarto-`docs/` ook GM-tekst bevat (wel: `docs/` is gerenderd uit alle `.md`, dus waarschijnlijk). |
| E1.4 | Controle op de huidige publieke site: staat er GM-tekst in `docs/` (GitHub Pages)? | Claude, alleen lezen | `grep -rl "Not for players" docs/` | uitvoer tonen | TODO | niet gedaan |

Let op: de test in E1.1 gebruikt bestanden die al in de (publieke) repo staan; er is niets uit een privé bron gebruikt.

## Golf3 (6 dec 2026): E1.4 gedaan, belangrijke vondst

| ID | Taak | Wie | Test | Demo | Status | Bewijs |
|---|---|---|---|---|---|---|
| E1.4 | Controle: staat er GM-tekst in de gepubliceerde site? | Claude, alleen lezen | `grep -rlE "<markers>" docs/` en `curl` op de live URL | uitvoer | KLAAR (de controle). **Uitkomst: ja, GM-tekst is publiek** | Markers: `Not for players`, `GM reference`, `GM document`, `GM Toolkit`, `Living World System`, `Ten people are carrying the sun`. `docs/` (211 bestanden in git) heeft **45** html-pagina's met een marker (o.a. `master-plot`, `gm-tools`, `plot-overview`-tekst, `session4/5`, `factions-guide`, `monsters-bestiary`). Repo is PUBLIC (`gh repo view`), Pages `build_type: workflow`. Live: `curl -s -o /dev/null -w '%{http_code}' https://dnd-kamitor.github.io/The-Price-of-Dawn/master-plot.html` = 200 en de pagina bevat "Not for players"/"GM reference" (5 treffers); `gm-tools.html` 200 met 7 treffers. 44 van de 45 gemarkeerde pagina's geven live 200. Ook de bron-`.md` met GM-markers staat in de publieke repo (15 bestanden, o.a. `master-plot.md`, `plot-overview.md`, `setting.md`, `index.md`). `passwords.kdbx` staat wel in de werkmap maar is genegeerd door git (`git check-ignore` = ja) en zit niet in de historie (`git log --all -- '*.kdbx'` = 0). Niets gewijzigd, niets gepusht. |
| E1.5 | Eerst bepalen welke pagina's offline moeten (Chris), dan pas publicatie veranderen (Quartz met `private/` of Pages tijdelijk uit) | Chris (besluit) | na de maatregel: dezelfde `curl` op `master-plot.html` geeft 404 en `grep` op de nieuwe site = 0 | – | TODO | E1.1-proef toont dat Quartz dit filter kan; de repo-historie blijft wel leesbaar zolang de repo publiek is |
