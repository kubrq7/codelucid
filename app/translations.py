# -*- coding: utf-8 -*-
"""
CodeLucid - TR/EN dil desteği (ortak arayüz metinleri ve yardımcı fonksiyonlar)

Şablonlarda kullanım:
    {{ t('anahtar') }}                 -> aşağıdaki sözlükten, aktif dilde metin
    {{ L('English text', 'Türkçe') }}  -> metni olduğu yerde iki dilde yaz
    {% if lang == 'tr' %} ... {% else %} ... {% endif %}   -> uzun içerik blokları

NOT: Buradaki metinler sana ait sabit metinlerdir; basit HTML (<strong>, <br>) içerebilir.
"""

import logging

from flask import has_request_context, session
from markupsafe import Markup

log = logging.getLogger("codelucid.i18n")

SUPPORTED_LANGS = ("en", "tr")
DEFAULT_LANG = "en"

TRANSLATIONS = {
    "en": {
        # Genel
        "site_title": "CodeLucid | Enterprise Workspace",
        "lang_switch_label": "Language",
        "lang_en_title": "Switch to English",
        "lang_tr_title": "Switch to Turkish",
        "back_to_home": "← Back to Home",
        "back_to_lessons": "← Back to Lessons",
        "back_to_quiz_lab": "← Back to Quiz Lab",
        "menu_open": "Open menu",
        "menu_close": "Close menu",
        # Quiz arayüzü
        "quiz_question": "Question",
        "quiz_of": "of",
        "quiz_correct_label": "Correct",
        "quiz_reason": "Reason",
        "quiz_submit": "Submit Answer",
        "quiz_next": "Next Question",
        "quiz_finish": "Finish Evaluation",
        "quiz_restart": "Restart Verification Pipeline",
        "quiz_result_loading_title": "Evaluation Processing...",
        "quiz_result_loading_text": "Infrastructure metrics computed.",
        "quiz_perfect_title": "Infrastructure Flawless!",
        "quiz_perfect_text": "All conceptual runtime operations verified perfectly without compiler interventions.",
        "quiz_good_title": "Compilation Successful",
        "quiz_good_text": "Core mechanics operate within nominal parameters. Review flagged scopes to secure production parity.",
        "quiz_fail_title": "Traceback Interception Error",
        "quiz_fail_text": "Inconsistent structural tracking verified. Re-evaluate architecture documentation and re-execute pipeline compilation.",
        "quiz_not_found": "Quiz questions not found.",
        # Playground (Learn with Code)
        "playground_ok": "Code executed successfully.",
        "playground_error": "Error occurred.",
        "playground_timeout": "Execution timed out.",
        "playground_no_output": "No output returned.",
    },
    "tr": {
        # Genel
        "site_title": "CodeLucid | Kurumsal Çalışma Alanı",
        "lang_switch_label": "Dil",
        "lang_en_title": "İngilizceye geç",
        "lang_tr_title": "Türkçeye geç",
        "back_to_home": "← Ana Sayfaya Dön",
        "back_to_lessons": "← Derslere Dön",
        "back_to_quiz_lab": "← Soru Laboratuvarına Dön",
        "menu_open": "Menüyü aç",
        "menu_close": "Menüyü kapat",
        # Quiz arayüzü
        "quiz_question": "Soru",
        "quiz_of": "/",
        "quiz_correct_label": "Doğru",
        "quiz_reason": "Açıklama",
        "quiz_submit": "Cevabı Gönder",
        "quiz_next": "Sonraki Soru",
        "quiz_finish": "Değerlendirmeyi Bitir",
        "quiz_restart": "Testi Yeniden Başlat",
        "quiz_result_loading_title": "Değerlendirme Hesaplanıyor...",
        "quiz_result_loading_text": "Sonuçların hazırlanıyor.",
        "quiz_perfect_title": "Altyapı Kusursuz!",
        "quiz_perfect_text": "Tüm kavramsal çalışma zamanı işlemleri, derleyici müdahalesi olmadan kusursuzca doğrulandı.",
        "quiz_good_title": "Derleme Başarılı",
        "quiz_good_text": "Temel mekanikler normal parametreler içinde çalışıyor. Üretim seviyesine ulaşmak için işaretlenen konuları gözden geçir.",
        "quiz_fail_title": "Traceback Hatası Yakalandı",
        "quiz_fail_text": "Tutarsız yapısal takip tespit edildi. Dokümantasyonu yeniden incele ve testi tekrar çalıştır.",
        "quiz_not_found": "Sorular bulunamadı.",
        # Playground (Learn with Code)
        "playground_ok": "Kod başarıyla çalıştırıldı.",
        "playground_error": "Bir hata oluştu.",
        "playground_timeout": "Çalıştırma zaman aşımına uğradı.",
        "playground_no_output": "Çıktı döndürülmedi.",
    },
}

# JavaScript tarafına (window.I18N) aktarılacak anahtarlar
JS_KEYS = (
    "quiz_submit",
    "quiz_next",
    "quiz_finish",
    "quiz_perfect_title",
    "quiz_perfect_text",
    "quiz_good_title",
    "quiz_good_text",
    "quiz_fail_title",
    "quiz_fail_text",
    "playground_ok",
    "playground_error",
)


def normalize_lang(code):
    """Geçerli bir dil kodu ise küçük harfle döndürür, değilse None."""
    code = (code or "").strip().lower()
    return code if code in SUPPORTED_LANGS else None


def get_current_lang():
    """Session'daki dili döndürür. Yoksa veya geçersizse varsayılan dil (EN)."""
    if not has_request_context():
        return DEFAULT_LANG
    return normalize_lang(session.get("lang")) or DEFAULT_LANG


_WARNED = set()


def _warn_once(kind, lang, key):
    """Eksik çeviri sessizce İngilizce kalmasın: her anahtar için bir kez uyarı yazar."""
    marker = (kind, lang, key)
    if marker not in _WARNED:
        _WARNED.add(marker)
        log.warning("Eksik %s çevirisi (%s): %s", kind, lang, key)


def get_translation(lang, key):
    """Düz metin döndürür. Anahtar o dilde yoksa İngilizceye (uyarı loglanır), o da yoksa anahtarın kendisine düşer."""
    table = TRANSLATIONS.get(lang) or TRANSLATIONS[DEFAULT_LANG]
    if key in table:
        return table[key]
    if lang != DEFAULT_LANG:
        _warn_once("anahtar", lang, key)
    return TRANSLATIONS[DEFAULT_LANG].get(key, key)


def translate(key):
    """Şablonlarda t('anahtar')."""
    return Markup(get_translation(get_current_lang(), key))


def pick(en_text, tr_text):
    """Şablonlarda L('English', 'Türkçe'). Türkçe boşsa İngilizce gösterilir (uyarı loglanır)."""
    if get_current_lang() == "tr":
        if tr_text:
            return Markup(tr_text)
        _warn_once("L()", "tr", (en_text or "")[:60])
    return Markup(en_text)


def get_js_strings(lang):
    """JavaScript için {anahtar: metin} sözlüğü."""
    return {key: get_translation(lang, key) for key in JS_KEYS}


def find_missing_translations():
    """TRANSLATIONS içinde bir dilde olup diğerinde olmayan anahtarları döndürür: {dil: [anahtarlar]}."""
    missing = {}
    for lang in SUPPORTED_LANGS:
        others = set().union(*(set(TRANSLATIONS[o]) for o in SUPPORTED_LANGS if o != lang))
        gap = sorted(others - set(TRANSLATIONS[lang]))
        if gap:
            missing[lang] = gap
    for key in JS_KEYS:
        for lang in SUPPORTED_LANGS:
            if key not in TRANSLATIONS[lang]:
                missing.setdefault(lang, []).append(key)
    return missing
