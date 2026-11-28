from flask import Flask, redirect, request, session
from urllib.parse import urlencode
import os

from app.translations import (
    SUPPORTED_LANGS,
    get_current_lang,
    get_js_strings,
    normalize_lang,
    pick,
    translate,
)


def create_app(config_class="config.Config"):
    app = Flask(
        __name__,
        template_folder=os.path.join(os.path.dirname(__file__), "templates")
    )
    app.config.from_object(config_class)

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
        """Tüm şablonlarda: lang, t(), L(), js_i18n kullanılabilir."""
        lang = get_current_lang()
        return {
            "lang": lang,
            "t": translate,
            "L": pick,
            "js_i18n": get_js_strings(lang),
            "supported_langs": SUPPORTED_LANGS,
        }
    # -----------------------------------------------------------------------

    # Blueprints
    from app.main.routes import main_bp
    from app.playground.routes import playground_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(playground_bp)

    print("Template folder:", app.template_folder)
    return app