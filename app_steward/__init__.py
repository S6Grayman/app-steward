from flask import Flask, jsonify, render_template

from app_steward.adapters.demo import DemoAdapter
from app_steward.catalog_staging import stage_catalog_csv

__all__ = ["create_app", "stage_catalog_csv"]


def create_app(config=None, adapter=None):
    app = Flask(__name__)
    if config:
        app.config.update(config)
    app.extensions["steward_adapter"] = adapter or DemoAdapter()

    @app.get("/")
    def dashboard():
        counts = app.extensions["steward_adapter"].dashboard_counts()
        return render_template("dashboard.html", counts=counts)

    @app.get("/accounts")
    def accounts():
        summaries = app.extensions["steward_adapter"].account_summaries()
        return render_template("accounts.html", accounts=summaries)

    @app.get("/catalog")
    def catalog():
        records = app.extensions["steward_adapter"].catalog_records()
        return render_template("catalog.html", records=records)

    @app.get("/media")
    def media():
        items = app.extensions["steward_adapter"].media_queue()
        return render_template("media.html", items=items)

    @app.get("/operations")
    def operations():
        return render_template("operations.html")

    @app.get("/healthz")
    def healthz():
        return jsonify(adapter="demo", status="ok")

    return app
