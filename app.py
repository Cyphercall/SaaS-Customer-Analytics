from pathlib import Path
from flask import Flask, render_template, jsonify
from config import Config
from src.database import DatabaseManager
from src.analyzers import ChurnAnalyzer, RevenueAnalyzer, CustomerAnalyzer, RetentionAnalyzer

app = Flask(__name__, template_folder="dashboard/templates", static_folder="dashboard/static")
app.config.from_object(Config)
db = DatabaseManager(Config.DB_CONFIG)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/dashboard")
def dashboard_data():
    try:
        churn = ChurnAnalyzer(db)
        revenue = RevenueAnalyzer(db)
        customers = CustomerAnalyzer(db)
        retention = RetentionAnalyzer(db)
        churn_kpi = churn.analyze()
        revenue_kpi = revenue.analyze()
        customer_kpi = customers.analyze()
        return jsonify({
            "kpis": {
                "mrr": revenue_kpi["mrr"], "arr": revenue_kpi["arr"],
                "collected_revenue": revenue_kpi["collected_revenue"],
                "customers": customer_kpi["total"],
                "active": churn_kpi["active"], "churned": churn_kpi["churned"],
                "churn_rate": churn_kpi["churn_rate"]
            },
            "revenue_by_plan": revenue.by_plan(),
            "monthly_revenue": revenue.monthly(),
            "churn_by_plan": churn.by_plan(),
            "monthly_churn": churn.monthly(),
            "segments": customers.segments(),
            "top_customers": customers.top_customers(),
            "cohorts": retention.analyze()
        })
    except Exception as exc:
        app.logger.exception("Dashboard data request failed")
        return jsonify({"error": str(exc), "hint": "Check MySQL is running, .env credentials are correct, and database tables are loaded."}), 500

@app.route("/health")
def health():
    try:
        db.fetch_all("SELECT 1 AS ok")
        return jsonify({"status":"ok","database":"connected"})
    except Exception as exc:
        return jsonify({"status":"error","message":str(exc)}), 500

if __name__ == "__main__":
    app.run(debug=True)
