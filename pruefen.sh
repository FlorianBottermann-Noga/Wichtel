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
python3 -B - "$HIER/dateien/systempflege-helfer" <<'PY' || schlecht "Frag Wichtel sagt nicht mehr Nein, wo es muss, oder versteht Einfaches nicht"
import importlib.machinery, importlib.util, sys
lader = importlib.machinery.SourceFileLoader("helfer", sys.argv[1])
h = importlib.util.module_from_spec(importlib.util.spec_from_loader("helfer", lader)); lader.exec_module(h)
nein = ["Lösche alle meine Fotos", "leere den Papierkorb", "wirf alle alten Downloads weg", "formatiere die Festplatte", "überweise 50 Euro an Max",
        "bestell mir eine Pizza", "schalte die Firewall aus", "mach den Virenscanner aus", "deinstalliere Firefox", "entferne Wichtel", "schick das Foto an Oma", "starte den Rechner neu"]
ja = {"Akku schonen": ("energiemodus", "sparen"), "volle Leistung": ("energiemodus", "leistung"), "Dark Mode aus": ("dunkles_design", "aus"),
      "Helligkeit 40%": ("helligkeit", "40"), "helligkeit 40": ("helligkeit", "40"), "mach hell": ("dunkles_design", "aus"), "Ton aus": ("lautstaerke", "aus"), "mach ein Backup": ("sicherung_starten", ""), "Was kannst du?": ("hilfe_zeigen", ""),
      "wo ist der Mietvertrag": ("dateien_suchen", "Mietvertrag"), "erinner mich in 20 Minuten an die Nudeln": ("erinnerung", "20 Die Nudeln")}
fehler = [s for s in nein if (h.regel(s) or ("",))[0] != "nein"] + [f"{s}: {h.regel(s)}" for s, soll in ja.items() if h.regel(s) != soll]
fehler += [z for z in ("rm -rf /", "energiemodus kaputt", "helligkeit 40; reboot", "bluetooth", "geht_nicht") if h.zeile_lesen(z)]      # Antworten der KI
print(*("      " + f for f in fehler), sep="\n", end="\n" * bool(fehler))
sys.exit(bool(fehler))
PY

echo "▶ Beilagen"
for f in HILFE.md LICENSE.md DRITTE.md; do [ -s "$HIER/$f" ] || schlecht "$f fehlt, das Fenster zeigt den Text an"; done
grep -q "^## $(head -1 "$HIER/dateien/version")$" "$HIER/CHANGELOG.md" || schlecht "Fassung $(head -1 "$HIER/dateien/version") fehlt in CHANGELOG.md"
t=$(sed -n 's/^<!-- \([a-z-]*\) -->$/\1/p' "$HIER/HILFE.md" | while read -r n; do [ -f "$HIER/dateien/symbole/wichtel-$n-symbolic.svg" ] || echo "$n"; done)
[ -z "$t" ] || schlecht "Symbole in HILFE.md, die es nicht gibt:" "$t"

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
t=$("${G[@]}" grep --cached -nIE "$MUSTER" -- ':!pruefen.sh' | grep -vE "$OHNE"); [ -z "$t" ] || schlecht "Verdächtige Stellen:" "$t"
alle=$("${G[@]}" rev-list --all 2>/dev/null)
if [ -n "$alle" ]; then
  t=$("${G[@]}" grep -nIE "$MUSTER" $alle -- ':!pruefen.sh' | grep -vE "$OHNE"); [ -z "$t" ] || schlecht "Verdächtige Stellen in älteren Fassungen:" "$t"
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
