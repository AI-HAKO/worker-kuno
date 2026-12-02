# worker-kuno

Arbeitspferd von AIbex AIBOS (Typ `worker`, `kind: script`, Version 0.1.0) für den Assistenten Kuno: ein Python mit

| Paket | Zweck |
|---|---|
| [music21](https://github.com/cuthbertLab/music21) 10.5.2 | MusicXML lesen (Entwurf aus der Notenerkennung) |
| [tinysoundfont](https://github.com/nwhitehead/pytinysoundfont) 0.3.7 | Klang aus einem SoundFont (`.sf2`) berechnen, offline |
| [lameenc](https://github.com/chrisstaite/lameenc) 1.9.0 | MP3 schreiben (LAME) |
| numpy 2.5.5 | Audio-Daten |

26 Pakete aus PyPI, installiert mit Hashes, ohne `pyaudio`. Das Paket bringt keinen eigenen Code mit; den liefert Kunos Skill `kuno-stimmen`.

`tinysoundfont` gibt es für Python 3.14 nur als Quellpaket. Das setup (ein venv mit dem neuesten `python3.14` … `python3.11` im `PATH`) baut es deshalb beim Einrichten; dafür müssen die Xcode Command Line Tools installiert sein (`xcode-select --install`).

## Holen

```bash
aibos --fetch worker-kuno --from <pfad-zu-diesem-repo>
```

## Aufruf

Über den Weiterleiter `~/.aibos/bin/kuno-python`:

```bash
~/.aibos/bin/kuno-python <skill>/kuno.py <befehl> …
```

Der Weiterleiter setzt `AIBOS_MODELS_DIR=~/.aibos/models/worker-kuno`. Dort legt Kunos Skript beim ersten Lauf den SoundFont [GeneralUser GS](https://github.com/mrbumpy409/GeneralUser-GS) ab (32 MB, freie Lizenz, mit Prüfsumme).

## Lock erneuern

`requirements.in` nennt die Quelle; `tools/lock.py <freeze> worker/requirements.lock` schreibt die Datei mit den Hashes aller Dateien auf PyPI. Ein neues Lock ist eine neue Version des Pakets.
