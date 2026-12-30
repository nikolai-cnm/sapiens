# Sapiens: kapitel for kapitel

Yuval Noah Hararis *Sapiens* gennemgået på dansk ét kapitel ad gangen: først budskabet, derefter historier og eksempler fra bogen, og til sidst taktikker med trin og et kort citat fra originalteksten.

**Læs siden:** https://nikolai-cnm.github.io/sapiens/

Taktikkerne er udledt af bogens pointer. Harari skriver historie og giver sjældent råd.

## Sådan er siden bygget

- `data/k00.json` til `data/k21.json`: ét kapitel pr. fil (tidslinje = 0, efterskrift = 21) med `t`, `orig`, `essence`, `forklaring` og `items` (`Historie`, `Eksempel`, `Taktik`). Taktikker har også `trin` og `citat`.
- `skabelon.html`: layout og kode.
- `build.py`: tjekker data, fletter dem ind i skabelonen og skriver `index.html`.

Ret i en JSON-fil, kør `python3 build.py`, og push til `main`.

Uofficiel læsenote skrevet med egne ord. Rettighederne til bogen og citaterne tilhører forfatteren og forlaget.

## Stil spørgsmål

Knappen nederst til højre er et chatfelt, der hentes fra https://bogchat.vercel.app og kræver en adgangskode. Koden til det ligger ikke i dette repo.
