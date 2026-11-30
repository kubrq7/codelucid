# -*- coding: utf-8 -*-
"""
CodeLucid - çeviri ve sayfa denetimi.   Kullanım:  python check_translations.py

Yaptıkları:
  1. translations.py içinde bir dilde olup diğerinde olmayan anahtarları bulur.
  2. Soru Laboratuvarı verisinde (app/content/quiz_content.py) eksik/bozuk alanları bulur.
  3. Tüm sayfaları hem İngilizce hem Türkçe açar; hata veren sayfaları listeler.
  4. Türkçe sayfalarda hâlâ İngilizce kalmış gibi görünen paragrafları listeler.
Hata bulursa çıkış kodu 1 olur.
"""
import json
import re
import sys

from app import create_app
from app.content.quiz_content import QUIZ_CONTENT
from app.translations import find_missing_translations

ENGLISH_WORDS = set(
    "the and with of to is are for that this it as by an or be from on at can will not into "
    "which when your you their they have has what".split()
)


def main():
    problems = 0
    app = create_app()
    client = app.test_client()

    missing = find_missing_translations()
    print("1) Eksik çeviri anahtarı:", missing or "yok")
    problems += bool(missing)

    quiz_problems = []
    for quiz_id, quiz in QUIZ_CONTENT.items():
        for number, q in enumerate(quiz["questions"], 1):
            if len(q["options"]) < 2 or not (0 <= q["answer"] < len(q["options"])):
                quiz_problems.append((quiz_id, number, "şık/cevap hatası"))
            for field in ("title", "statement", "reason"):
                value = q[field]
                if isinstance(value, (tuple, list)) and not (value[0].strip() and value[1].strip()):
                    quiz_problems.append((quiz_id, number, field + " boş"))
    print("2) Soru verisi sorunları:", quiz_problems or "yok")
    problems += bool(quiz_problems)

    paths = sorted(
        r.rule for r in app.url_map.iter_rules()
        if "GET" in r.methods and not r.arguments and not r.rule.startswith("/static")
    )
    broken, english_left = [], []
    for lang in ("en", "tr"):
        client.get("/set-lang/" + lang)
        for path in paths:
            response = client.get(path)
            if response.status_code not in (200, 302):
                broken.append((lang, path, response.status_code))
                continue
            if lang != "tr" or response.mimetype != "text/html":
                continue
            html = response.data.decode("utf-8")
            html = re.sub(r"<style>.*?</style>|<script.*?</script>|<pre.*?</pre>|<code.*?</code>", "", html, flags=re.S)
            for block in re.findall(r"<(?:h1|h2|h3|p|li|label|span)[^>]*>(.*?)</(?:h1|h2|h3|p|li|label|span)>", html, flags=re.S):
                text = re.sub(r"<[^>]+>", " ", block)
                words = [w for w in re.findall(r"[A-Za-z']+", text.lower()) if w in ENGLISH_WORDS]
                if len(words) >= 3:
                    english_left.append((path, text.strip()[:80]))
    print("3) Açılmayan sayfalar:", broken or "yok")
    print("4) Türkçe sayfalarda İngilizce gibi görünen metinler:", english_left[:15] or "yok")
    problems += bool(broken) + bool(english_left)

    print("\nSonuç:", "SORUN VAR" if problems else "her şey temiz")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
