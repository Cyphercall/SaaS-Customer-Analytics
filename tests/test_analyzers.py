class FakeDB:
    def fetch_all(self, query, params=None):
        if "COUNT(*) total" in query:
            return [{"total":10,"churned":2,"active":8}]
        if "SUM(monthly_revenue)" in query:
            return [{"value":500.0}]
        if "SUM(amount)" in query:
            return [{"value":1200.0}]
        return []

def test_churn_rate_calculation():
    from src.analyzers import ChurnAnalyzer
    result = ChurnAnalyzer(FakeDB()).analyze()
    assert result["churn_rate"] == 20.0
    assert result["active"] == 8
