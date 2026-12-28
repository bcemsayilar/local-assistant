#!/usr/bin/env python3
"""rm kapisi: Claude Code PreToolUse (Bash) kancasi. Kurucu karari 2026-12-28 ("Kur").

Sorun: `cd X; rm -f yeni/*` gibi cd sonrasi goreli yolla rm, bypass modunda bile kurucuya
"Dangerous rm operation ... can't follow the directory changes" onay sorusu acar.
Kanca bu komutlari calismadan geri cevirir ve ajana dogru bicimi soyler. Izin vermez, yalniz reddeder;
Claude Code'un kendi guvenlik kontrolu gevsetilmez.

Reddedilen:
  1. ayni komutta daha once cd ya da pushd varken goreli yolla rm (/ ya da ~ ile baslamayan arguman)
  2. degiskenli rm argumani: her degisken ${AD:?} biciminde degilse ($HOME ve ~ serbest)
Serbest: tirnak icindeki metin (ssh 'rm ...', bash -c "..."), heredoc govdesi, git rm.

Kural metni: global CLAUDE.md "cd basarisiz olabilir", GAG working-agreement.md "Shell traps".
Testler: hooks/test_rm_kapisi.py
"""
import json
import re
import shlex
import sys

MESAJ = (
    "rm kapisi: bu komut reddedildi ({sebep}). cd sonrasi goreli yolla ya da ciplak degiskenle rm "
    "kurucuya onay sorusu acar. Tam yol yaz (ornek rm -f /tam/yol/yeni/*), silmeyi cd'siz ayri komuta al, "
    "degisken gerekiyorsa \"${{AD:?}}\" bicimini kullan ya da mktemp -d ile yeni klasor ac."
)

AYRAC = re.compile(r"^[;&|()]+$")
ONEK = {"sudo", "command", "builtin", "exec", "nice", "nohup", "time"}
ATAMA = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")
HEREDOC = re.compile(r"<<-?\s*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\1")


def heredoc_sil(komut):
    """Heredoc govdelerini atar; acilis satiri kalir."""
    cikti, bekle = [], []
    for satir in komut.split("\n"):
        if bekle:
            if satir.strip() == bekle[0]:
                bekle.pop(0)
            continue
        cikti.append(satir)
        bekle = [m.group(2) for m in HEREDOC.finditer(satir)]
    return "\n".join(cikti)


def satir_ayir(komut):
    """Tirnak disindaki satir sonlarini ; yapar (shlex satir sonunu bosluk sayar)."""
    out, tek, cift, kac = [], False, False, False
    for ch in komut:
        if kac:
            out.append(ch)
            kac = False
            continue
        if ch == "\\" and not tek:
            out.append(ch)
            kac = True
            continue
        if ch == "'" and not cift:
            tek = not tek
        elif ch == '"' and not tek:
            cift = not cift
        elif ch == "\n" and not tek and not cift:
            out.append(" ; ")
            continue
        out.append(ch)
    return "".join(out)


def degisken_tehlikeli(arg):
    if "$" not in arg:
        return False
    kalan = re.sub(r"\$\{[A-Za-z_][A-Za-z0-9_]*:\?[^}]*\}", "", arg)
    kalan = re.sub(r"\$\{?HOME\}?", "", kalan)
    return "$" in kalan


def incele(komut):
    """Reddedilecekse sebep metni, degilse None doner."""
    try:
        metin = satir_ayir(heredoc_sil(komut))
        lx = shlex.shlex(metin, posix=True, punctuation_chars=True)
        lx.whitespace_split = True
        lx.commenters = ""
        jetonlar = list(lx)
    except ValueError:
        return None  # ayrisamayan komut: karari Claude Code'un kendi kontrolune birak
    cd_goruldu = False
    i, n = 0, len(jetonlar)
    while i < n:
        # komut basi: atamalari ve onekleri atla
        while i < n and (AYRAC.match(jetonlar[i]) or ATAMA.match(jetonlar[i]) or jetonlar[i] in ONEK):
            i += 1
        if i >= n:
            break
        bas = jetonlar[i]
        j = i + 1
        while j < n and not AYRAC.match(jetonlar[j]):
            j += 1
        args = jetonlar[i + 1:j]
        if bas in ("cd", "pushd"):
            cd_goruldu = True
        elif bas == "rm" or bas.endswith("/rm"):
            secenek_bitti = False
            for a in args:
                if not secenek_bitti and a == "--":
                    secenek_bitti = True
                    continue
                if not secenek_bitti and a.startswith("-"):
                    continue
                if degisken_tehlikeli(a):
                    return "degiskenli arguman %s, ${AD:?} bicimi yok" % a
                if cd_goruldu and not (a.startswith("/") or a.startswith("~") or a.startswith("$HOME") or a.startswith("${HOME}")):
                    return "cd sonrasi goreli yol %s" % a
        i = j + 1
    return None


def main():
    try:
        veri = json.load(sys.stdin)
    except Exception:
        return 0
    if veri.get("tool_name") != "Bash":
        return 0
    komut = (veri.get("tool_input") or {}).get("command") or ""
    if "rm" not in komut:
        return 0
    sebep = incele(komut)
    if sebep:
        sys.stderr.write(MESAJ.format(sebep=sebep) + "\n")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
