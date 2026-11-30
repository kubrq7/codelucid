from flask import Flask, redirect, request, session
from urllib.parse import urlencode
import hashlib
import logging
import os

from app.content.quiz_content import get_quiz
from app.translations import (
    SUPPORTED_LANGS,
    find_missing_translations,
    get_current_lang,
    get_js_strings,
    normalize_lang,
    pick,
    translate,
)


def _static_version(static_dir):
    """CSS/JS içeriğinden kısa bir sürüm kodu üretir (?v=...). Dosya değişince tarayıcı önbelleği yenilenir."""
    digest = hashlib.md5()
    for sub in ("css", "js"):
        folder = os.path.join(static_dir, sub)
        if not os.path.isdir(folder):
            continue
        for name in sorted(os.listdir(folder)):
            path = os.path.join(folder, name)
            if os.path.isfile(path):
                with open(path, "rb") as handle:
                    digest.update(handle.read())
    return digest.hexdigest()[:10]


def create_app(config_class="config.Config"):
    app = Flask(
        __name__,
        template_folder=os.path.join(os.path.dirname(__file__), "templates")
    )
    app.config.from_object(config_class)

    static_version = _static_version(os.path.join(os.path.dirname(__file__), "static"))

    # Eksik çeviri anahtarlarını açılışta bildir (CODELUCID_STRICT_I18N=1 ise hata ver)
    missing = find_missing_translations()
    if missing:
        message = "Eksik çeviri anahtarları: %s" % missing
        if os.environ.get("CODELUCID_STRICT_I18N") == "1":
            raise RuntimeError(message)
        logging.getLogger("codelucid.i18n").warning(message)

    # --- DİL DESTEĞİ (TR / EN) ---------------------------------------------
    @app.before_request
    def apply_lang_query():
        """
        Paylaşılabilir dil linkleri: site.com/?lang=tr
        Dili session'a yazar ve adres çubuğunu ?lang olmadan temiz sayfaya yönlendirir.
        """
        if request.method != "GET" or "lang" not in request.args:
            return None

        lang = normalize_lang(request.args.get("lang"))
        if lang:
            session["lang"] = lang
            session.permanent = True

        path = request.path
        if not path.startswith("/") or path.startswith("//"):
            return None

        remaining = [
            (key, value)
            for key, value in request.args.items(multi=True)
            if key != "lang"
        ]
        if remaining:
            path = path + "?" + urlencode(remaining)
        return redirect(path)

    @app.context_processor
    def inject_i18n():
        """Tüm şablonlarda: lang, t(), L(), js_i18n, get_quiz(), static_version kullanılabilir."""
        lang = get_current_lang()
        return {
            "lang": lang,
            "t": translate,
            "L": pick,
            "js_i18n": get_js_strings(lang),
            "supported_langs": SUPPORTED_LANGS,
            "get_quiz": get_quiz,
            "static_version": static_version,
        }
    # -----------------------------------------------------------------------

    # Blueprints
    from app.main.routes import main_bp
    from app.playground.routes import playground_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(playground_bp)

    print("Template folder:", app.template_folder)
    return app