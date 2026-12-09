# lyd-og-signaler
Python-eksperiment med lyd: generering av toner og låter fra notefiler, bruk av effekter som uttoning og bølgeformmanipulering, samt fjerning av støy fra et lydsignal. Utviklet ved hjelp av NumPy, wave og Matplotlib.

## Filer
- `lyd.py`: lager sinustoner, leser en melodi fra `noter_lyd.txt` og skriver lyden til `.wav`-filer. Inneholder også en uttoning (fade ut) og en forenklet versjon av lyden.
- `noter_lyd.txt`: noter og varighet for melodien. Hver linje har en tone (A–G, eller `-` for pause) og tid i sekunder.
- `konkurranse_Handren.py`: konkurranseoppgave der et støyfylt lydsignal renses for pigger og volumendringer.

## Kjøring

Installer bibliotekene:

```
pip install numpy matplotlib
```

Kjør melodien:

```
python lyd.py
```

Dette lager lydfilene `filnavn.wav`, `sangen.wav`, `fade_ut.wav` og `forenklet.wav` i samme mappe.

## Merk

`konkurranse.py` leser lyden fra en fil som heter `kode.pickle`. Denne filen er en del av konkurransematerialet og er ikke med i repoet.

Dette er første prsjekt
