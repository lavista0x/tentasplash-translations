# Tentasplash translations

All texts of the game **Tentasplash**, a 4 vs 4 paint battle. Everyone is welcome to help translate.

*Deutsch: [Anleitung weiter unten](#auf-deutsch)*

<!-- status -->
| Language | File | Done |
|---|---|---|
| Deutsch | [de.json](languages/de.json) | 333 / 333 (100 %) |
| English | [en.json](languages/en.json) | 333 / 333 (100 %) |
| Español | [es.json](languages/es.json) | 0 / 333 (0 %) |
| Français | [fr.json](languages/fr.json) | 0 / 333 (0 %) |
| Italiano | [it.json](languages/it.json) | 0 / 333 (0 %) |
| 日本語 | [ja.json](languages/ja.json) | 0 / 333 (0 %) |
| 한국어 | [ko.json](languages/ko.json) | 0 / 333 (0 %) |
| Nederlands | [nl.json](languages/nl.json) | 0 / 333 (0 %) |
| Polski | [pl.json](languages/pl.json) | 0 / 333 (0 %) |
| Português | [pt-BR.json](languages/pt-BR.json) | 0 / 333 (0 %) |
| Русский | [ru.json](languages/ru.json) | 0 / 333 (0 %) |
| Türkçe | [tr.json](languages/tr.json) | 0 / 333 (0 %) |
| Українська | [uk.json](languages/uk.json) | 0 / 333 (0 %) |
| 简体中文 | [zh-CN.json](languages/zh-CN.json) | 0 / 333 (0 %) |
<!-- /status -->

German is the original. English is a first draft and may be improved.

## How to help

**The easy way:** open [a new issue](../../issues/new/choose), pick "Post a translation" and write your texts there.

**Directly in the file:**
1. Open your language in the [languages](languages) folder and click the pencil.
2. Write your translation between the empty quotes on the right. Compare with [en.json](languages/en.json) or [de.json](languages/de.json).
3. Click "Commit changes" and then "Propose changes".

You don't have to finish everything. Empty texts simply stay empty.

## Rules

- Only change the text on the right, never the name on the left.
- Keep placeholders such as `%s`, `%d`, `%.1f` and `%%`, in the same order. The game puts names and numbers there.
- `\n` is a line break. Keep it.
- Keep it short: most texts sit on buttons or small signs.
- Tone: friendly, cheeky, informal. Jokes and weapon names may be reinvented so that they work in your language.
- Names stay as they are: Tentasplash, Nijimachi, Bruno, Tuka.
- Write your own translation. Do not copy texts from other games.

By sending a translation you allow it to be used and changed in Tentasplash.

Is your language missing? Open an issue, or run `python3 tools/translations.py new sv Svenska`.
Check your files with `python3 tools/translations.py check`.

## Auf Deutsch

Hier liegen alle Texte von Tentasplash. Deutsch ist das Original, Englisch ein erster Entwurf.

**Einfach:** [Neues Issue öffnen](../../issues/new/choose), „Post a translation“ wählen und die Texte reinschreiben.

**Direkt in der Datei:** Sprache im Ordner [languages](languages) öffnen, auf den Stift klicken, die Übersetzung rechts zwischen die leeren Anführungszeichen schreiben und vorschlagen.

Platzhalter wie `%s` und `%d` müssen in derselben Reihenfolge bleiben, der Name links bleibt unverändert. Wer eine Übersetzung schickt, erlaubt, dass sie in Tentasplash benutzt und angepasst wird.

**Neue Spieltexte eintragen:** erst in `languages/de.json`, dann `python3 tools/translations.py sync`. Das legt den Text in allen Sprachen leer an und zählt die Tabelle oben neu.
