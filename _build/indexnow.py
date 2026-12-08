#!/usr/bin/env python3
"""Avisa a IndexNow (Bing, Yandex, Seznam, Naver...) de las páginas nuevas o cambiadas.

Uso:
  python3 _build/indexnow.py            # páginas cuyo lastmod ha cambiado respecto al commit anterior
  python3 _build/indexnow.py --all      # todas las páginas del sitemap
  python3 _build/indexnow.py --base REF # compara con otro commit
Lo ejecuta GitHub Actions en cada publicación (.github/workflows/indexnow.yml).
"""
import json, os, re, subprocess, sys, time, urllib.request, urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = "maarstudiocreativo.com"
KEY = "e3ac8107780c5cc3ec6980c25ccb1601"
PAIR = re.compile(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>")


def sitemap(text):
    return dict(PAIR.findall(text))


def main():
    args = sys.argv[1:]
    now = sitemap(open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read())
    if "--all" in args:
        urls = list(now)
    else:
        base = args[args.index("--base") + 1] if "--base" in args else "HEAD~1"
        try:
            old = sitemap(subprocess.run(["git", "show", f"{base}:sitemap.xml"], cwd=ROOT, capture_output=True, text=True, check=True).stdout)
        except subprocess.CalledProcessError:
            old = {}
        urls = [u for u, d in now.items() if old.get(u) != d]
    if not urls:
        print("Sin páginas nuevas o cambiadas.")
        return
    key_url = f"https://{HOST}/{KEY}.txt"
    # Espera a que Hostinger publique el archivo de la clave (máx. ~5 min)
    for _ in range(30):
        try:
            if urllib.request.urlopen(key_url, timeout=20).read().decode().strip() == KEY:
                break
        except urllib.error.URLError:
            pass
        time.sleep(10)
    else:
        sys.exit(f"La clave no está publicada en {key_url}")
    body = json.dumps({"host": HOST, "key": KEY, "keyLocation": key_url, "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        r = urllib.request.urlopen(req, timeout=30)
        print(f"IndexNow {r.status}: {len(urls)} URL enviadas")
    except urllib.error.HTTPError as e:
        sys.exit(f"IndexNow {e.code}: {e.read().decode()[:300]}")
    for u in urls:
        print("  ", u)


if __name__ == "__main__":
    main()
