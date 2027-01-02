#!/usr/bin/env bash
# pruefen.sh – vor jedem Commit und Push: Skripte in Ordnung, keine privaten Daten im Repository?
# Läuft auch als Git-Hook (.githooks/pre-commit). Rückgabewert 0 = alles gut.
set -u
HIER="$(cd "$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")" && pwd)"
G=(git -C "$HIER"); fehler=0
schlecht() { echo "  ✗ $1"; [ -n "${2:-}" ] && printf '%s\n' "$2" | cut -c1-160 | sed 's/^/      /'; fehler=1; }

echo "▶ Skripte"
while read -r f; do
  case "$(head -1 "$HIER/$f" 2>/dev/null | tr -d '\0')" in
    '#!'*bash)    bash -n "$HIER/$f" 2>/dev/null || schlecht "Syntaxfehler in $f" ;;
    '#!'*' python3') python3 -c 'import ast,sys; ast.parse(open(sys.argv[1]).read())' "$HIER/$f" 2>/dev/null || schlecht "Syntaxfehler in $f" ;;
  esac
done < <("${G[@]}" ls-files)

echo "▶ Frag Wichtel"
t=$(python3 -B "$HIER/gestaltung/saetze.py" 2>&1) || schlecht "Frag Wichtel sagt nicht mehr Nein, wo es muss, oder versteht Einfaches nicht" "$t"
t=$(python3 -B "$HIER/gestaltung/nachschlagen.py" 2>&1) || schlecht "Beim Nachschlagen kommt das Falsche bei der KI an (gestaltung/nachschlagen.py)" "$t"

echo "▶ Leitplanken und Käfig der KI"
t=$(python3 -B "$HIER/gestaltung/leitplanken.py" 2>&1) || schlecht "Ein Angriff auf die KI kommt durch, oder Harmloses bleibt hängen (gestaltung/leitplanken.py)" "$t"

echo "▶ Programme"
t=$(python3 -B "$HIER/gestaltung/erkennen.py" 2>&1) || schlecht "Wichtel erkennt nicht, was schon da ist (gestaltung/erkennen.py)" "$t"

echo "▶ Sprachen"
t=$(python3 -B "$HIER/gestaltung/texte.py" --pruefen 2>&1) || schlecht "Übersetzungen fehlen oder passen nicht (python3 gestaltung/texte.py)" "$t"
for k in de en es fr; do
  for f in "hilfe/$k.md" "hilfe/dritte.$k.md" "hilfe/bedingungen.$k.md" "bilder/$k/wichtel.png" "bilder/$k/werkstatt.png" "bilder/$k/einstellungen.png" "bilder/$k/assistenz.png" "bilder/$k/frag-wichtel.gif" "README$([ $k = en ] || echo ".$k").md"; do [ -s "$HIER/$f" ] || schlecht "$f fehlt"; done
  diff <(grep -o '^<!--.*\|^#* ' "$HIER/hilfe/de.md") <(grep -o '^<!--.*\|^#* ' "$HIER/hilfe/$k.md") >/dev/null || schlecht "hilfe/$k.md hat andere Abschnitte als hilfe/de.md"
  # Stand, Abschnitte und Aufzählungen müssen in allen Sprachen gleich sein. Am Stand hängt, ob neu nach der Zustimmung gefragt wird
  diff <(grep -o '^<!--.*\|^#* \|^- \|^\*\*' "$HIER/hilfe/bedingungen.de.md") <(grep -o '^<!--.*\|^#* \|^- \|^\*\*' "$HIER/hilfe/bedingungen.$k.md") >/dev/null || schlecht "hilfe/bedingungen.$k.md passt nicht zu hilfe/bedingungen.de.md"
  grep -qx "<!-- $k -->" "$HIER/hilfe/lizenz.md" || schlecht "Kurzfassung der Lizenz fehlt: $k"
done
t=$(grep -n ' [–—] ' "$HIER"/hilfe/*.md "$HIER"/README*.md | sed "s#$HIER/##"); [ -z "$t" ] || schlecht "Gedankenstriche:" "$t"

echo "▶ Beilagen"
grep -q "^## $(head -1 "$HIER/dateien/version")$" "$HIER/CHANGELOG.md" || schlecht "Fassung $(head -1 "$HIER/dateien/version") fehlt in CHANGELOG.md"
t=$(sed -n 's/^<!-- \([a-z-]*\) -->$/\1/p' "$HIER/hilfe/de.md" | while read -r n; do [ -f "$HIER/dateien/symbole/wichtel-$n-symbolic.svg" ] || echo "$n"; done)
[ -z "$t" ] || schlecht "Symbole in der Hilfe, die es nicht gibt:" "$t"

echo "▶ Private Daten"
# 1. Nur ausdrücklich erlaubte Dateien (siehe .gitignore)
t=$("${G[@]}" ls-files -ci --exclude-standard); [ -z "$t" ] || schlecht "Dateien, die nicht ins Repository gehören:" "$t"

# 2. Allgemeine Muster: E-Mail-Adressen, private IP- und MAC-Adressen, Schlüssel, Zugangsdaten, Benutzerordner
MUSTER='[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}'
MUSTER+='|(^|[^0-9.])(10\.[0-9]{1,3}|192\.168|172\.(1[6-9]|2[0-9]|3[01]))\.[0-9]{1,3}\.[0-9]{1,3}'
MUSTER+='|([0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}'
MUSTER+='|BEGIN [A-Z ]*PRIVATE KEY|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9_-]{20,}|AIza[A-Za-z0-9_-]{30,}|ya29\.'
MUSTER+='|/home/[a-z][a-z0-9_-]+'
OHNE='@[a-z0-9]+\.(service|socket|timer)'     # systemd-Dienste wie name@geraet.service sind keine Adressen
KONTAKT='mail@bottermann-noga\.com'            # öffentliche Kontaktadresse des Urhebers, nur diese eine
NETZE='10\.0\.0\.0/8|172\.16\.0\.0/12|192\.168\.0\.0/16'      # so heißen alle Heimnetze der Welt zusammen
BEISPIEL='[A-Za-z0-9._%+-]+@example\.(org|com|net)(\.?([^A-Za-z0-9.-]|$))'      # für Beispiele reserviert, dort kann niemand ein Postfach haben
fremd() { sed -E "s#$KONTAKT|$NETZE|$BEISPIEL##g" | grep -E "$MUSTER" | grep -vE "$OHNE"; }
t=$("${G[@]}" grep --cached -nIE "$MUSTER" -- ':!pruefen.sh' | fremd); [ -z "$t" ] || schlecht "Verdächtige Stellen:" "$t"
alle=$("${G[@]}" rev-list --all 2>/dev/null)
if [ -n "$alle" ]; then
  t=$("${G[@]}" grep -nIE "$MUSTER" $alle -- ':!pruefen.sh' | fremd); [ -z "$t" ] || schlecht "Verdächtige Stellen in älteren Fassungen:" "$t"
fi

# 3. Namen dieses Rechners: Benutzer, voller Name, Rechnername. Erlaubt sind die Adresse des Repositorys und der Urheber in der Lizenz
URHEBER="Florian Bottermann-Noga \\(SlowAutomatics\\)"
konto=$("${G[@]}" remote get-url origin 2>/dev/null | sed -E 's#.*[:/]([^/]+)/[^/]+$#github(usercontent)?\\.com/\1#')
for n in "$(id -un)" "$(getent passwd "$(id -u)" | cut -d: -f5 | cut -d, -f1)" "$(hostname)"; do
  case "$n" in root|ubuntu|localhost|user|claude) continue ;; esac
  [ ${#n} -ge 4 ] || continue      # kürzere Namen kämen in gewöhnlichen Wörtern vor
  t=$("${G[@]}" grep --cached -nIiF -- "$n" | sed -E "s#${konto:-^$}##Ig; s#$URHEBER##g" | grep -iF -- "$n"); [ -z "$t" ] || schlecht "Name dieses Rechners oder Benutzers („$n“):" "$t"
done

# 4. Commits nur mit anonymer Absenderadresse
t=$({ "${G[@]}" log --all --format='%ae%n%ce' 2>/dev/null; "${G[@]}" config user.email; } | sort -u | grep -viE '^(noreply@|[^@]*@users\.noreply\.)')
[ -z "$t" ] || schlecht "Echte E-Mail-Adresse als Absender. Abhilfe: git config user.email \"noreply@users.noreply.github.com\"" "$t"

[ "$fehler" -eq 0 ] && echo "  ✓ Alles sauber, keine privaten Daten gefunden."
exit "$fehler"
