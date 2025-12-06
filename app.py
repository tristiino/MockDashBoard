# ──────────────────────────────────────────────────────────────────────────────
# APP ROUTER: Test Dashboard (Flask)
# PURPOSE: Serve HTML templates for the dashboard UI. This file only defines
#          page routes and returns Jinja templates; it contains no data logic.
# NOTE: If a page shows mock data, that mock is defined in its template/JS,
#       not here. Real API integration will happen in dedicated API modules.
# ──────────────────────────────────────────────────────────────────────────────

from flask import Flask, render_template, url_for

# Flask app + folders (templates/, static/) for Jinja and assets.
app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates",
    static_url_path="/static"
)

# Dev-only cache control to avoid stale JS/CSS while iterating locally.
# Safe to remove/tune for production/CDN.
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 0


# ───────────────────────────────
# Health / Test View
# ───────────────────────────────
@app.route('/test')
def test():
    """Render a simple test page to verify templating is wired."""
    return render_template('test.html' , title='test')


# ───────────────────────────────
# Home / Landing
# ───────────────────────────────
@app.route('/')
@app.route('/home', endpoint='home')
def home():
    """Landing dashboard (flashcards + links into sub-dashboards)."""
    return render_template('home.html')


# ───────────────────────────────
# Apps (EcoNet, Contractor, Friedrich)
# Templates: templates/apps/*.html
# ───────────────────────────────
@app.route('/apps/apps', endpoint='apps')
def apps():
    """Apps overview page listing app dashboards."""
    return render_template('apps/apps.html' , title='Apps')

@app.route("/apps/econet", endpoint="econet")
def econet():
    """EcoNet dashboard page."""
    return render_template("apps/econet.html", title="EcoNet")

@app.route('/apps/contractor', endpoint='contractor')
def contractor():
    """Contractor dashboard page."""
    return render_template('apps/contractor.html' , title='Contractor')

@app.route('/apps/friedrich', endpoint='friedrich')
def friedrich():
    """Friedrich dashboard page."""
    return render_template('apps/friedrich.html' , title='Friedrich')


# ───────────────────────────────
# TVM
# Templates: templates/tvm/*.html
# ───────────────────────────────
@app.route('/tvm/tvm')
def tvm():
    """TVM dashboard page."""
    return render_template('tvm/tvm.html' , title='TVM')


# ───────────────────────────────
# E2E Smoke Prod devices
# Templates: templates/e2e/*.html
# ───────────────────────────────
@app.route('/e2e/e2eSmokeProd', endpoint='e2e')
def e2e():
    """E2E Smoke Prod overview page."""
    return render_template('e2e/e2eSmokeProd.html' , title='E2E Smoke Prod')

@app.route('/e2e/gen5', endpoint='gen5')
def gen5():
    """Gen-5 page."""
    return render_template('e2e/gen5.html' , title='Gen-5')

@app.route('/e2e/single-thermostat', endpoint='single_thermostat')
def single_thermostat():
    """Single Thermostat page."""
    return render_template('e2e/singleThermo.html' , title='Single Thermostat')

@app.route('/e2e/triton', endpoint='triton')
def triton():
    """Triton page."""
    return render_template('e2e/triton.html' , title='Triton')

@app.route('/e2e/gladiator', endpoint='gladiator')
def gladiator():
    """Gladiator page."""
    return render_template('e2e/gladiator.html' , title='Gladiator')

@app.route('/e2e/ikonic', endpoint='ikonic')
def ikonic():
    """Ikonic page."""
    return render_template('e2e/ikonic.html' , title='Ikonic')

@app.route('/e2e/yellowstone', endpoint='yellowstone')
def yellowstone():
    """YellowStone page."""
    return render_template('e2e/yellowstone.html' , title='YellowStone')

@app.route('/e2e/zone-thermostat', endpoint='zone_thermostat')
def zone_thermostat():
    """Zone Thermostat page."""
    return render_template('e2e/zoneThermo.html' , title='Zone Thermostat')


# ───────────────────────────────
# Modular Control Boards (MCB)
# Templates: templates/mcb/*.html
# ───────────────────────────────
@app.route('/mcb/modularBoards', endpoint='modular_boards')
def modular_boards():
    """MCB overview page."""
    return render_template('mcb/modularBoards.html' , title='Modular Control Boards')

@app.route('/mcb/tromso', endpoint='tromso')
def tromso():
    """Tromso board page."""
    return render_template('mcb/tromso.html' , title='Tromso')

@app.route('/mcb/bluesif', endpoint='bluesif')
def bluesif():
    """Blue Sif board page."""
    return render_template('mcb/blueSif.html' , title='Blue Sif')

@app.route('/mcb/gota', endpoint='gota')
def gota():
    """Gota board page."""
    return render_template('mcb/gota.html' , title='Gota')


# ───────────────────────────────
# Entrypoint (dev)
# ───────────────────────────────
if __name__ == '__main__':
    # Local dev only; in production use a proper WSGI server (e.g., gunicorn).
    app.run(debug=True, port=5001)