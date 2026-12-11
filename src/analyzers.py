from abc import ABC, abstractmethod
import pandas as pd

class BaseAnalyzer(ABC):
    def __init__(self, db):
        self.db = db

    @abstractmethod
    def analyze(self):
        raise NotImplementedError

class ChurnAnalyzer(BaseAnalyzer):
    def analyze(self):
        rows = self.db.fetch_all("""
            SELECT COUNT(*) total,
                   SUM(subscription_status='Churned') churned,
                   SUM(subscription_status='Active') active
            FROM subscriptions
        """)
        row = rows[0]
        total = row["total"] or 0
        churned = row["churned"] or 0
        return {"total":total,"churned":churned,"active":row["active"] or 0,
                "churn_rate":round(churned/total*100,2) if total else 0}

    def by_plan(self):
        return self.db.fetch_all("""
            SELECT subscription_plan plan, COUNT(*) total,
                   SUM(subscription_status='Churned') churned,
                   ROUND(AVG(subscription_status='Churned')*100,2) churn_rate
            FROM subscriptions GROUP BY subscription_plan
            ORDER BY churn_rate DESC
        """)

    def monthly(self):
        return self.db.fetch_all("""
            SELECT DATE_FORMAT(end_date,'%Y-%m') month, COUNT(*) churned
            FROM subscriptions WHERE end_date IS NOT NULL
            GROUP BY DATE_FORMAT(end_date,'%Y-%m') ORDER BY month
        """)

class RevenueAnalyzer(BaseAnalyzer):
    def analyze(self):
        rows = self.db.fetch_all("""
            SELECT COALESCE(SUM(CASE WHEN subscription_status='Active'
                    THEN monthly_revenue ELSE 0 END),0) mrr,
                   COALESCE(SUM(CASE WHEN payment_status='Paid' THEN amount ELSE 0 END),0) collected
            FROM subscriptions s
            LEFT JOIN transactions t ON s.customer_id=t.customer_id
        """)
        # Avoid join multiplication: calculate each metric independently.
        mrr = self.db.fetch_all("SELECT COALESCE(SUM(monthly_revenue),0) value FROM subscriptions WHERE subscription_status='Active'")[0]["value"]
        collected = self.db.fetch_all("SELECT COALESCE(SUM(amount),0) value FROM transactions WHERE payment_status='Paid'")[0]["value"]
        return {"mrr":float(mrr),"arr":float(mrr)*12,"collected_revenue":float(collected)}

    def by_plan(self):
        return self.db.fetch_all("""
            SELECT subscription_plan plan, SUM(monthly_revenue) mrr
            FROM subscriptions WHERE subscription_status='Active'
            GROUP BY subscription_plan ORDER BY mrr DESC
        """)

    def monthly(self):
        return self.db.fetch_all("""
            SELECT DATE_FORMAT(transaction_date,'%Y-%m') month,
                   SUM(CASE WHEN payment_status='Paid' THEN amount ELSE 0 END) revenue
            FROM transactions GROUP BY DATE_FORMAT(transaction_date,'%Y-%m')
            ORDER BY month
        """)

class CustomerAnalyzer(BaseAnalyzer):
    def analyze(self):
        rows = self.db.fetch_all("""
            SELECT COUNT(*) total,
                   COUNT(DISTINCT country) countries,
                   COUNT(DISTINCT customer_segment) segments
            FROM customers
        """)
        return rows[0]

    def segments(self):
        return self.db.fetch_all("""
            SELECT c.customer_segment segment, COUNT(*) customers,
                   SUM(s.subscription_status='Churned') churned
            FROM customers c JOIN subscriptions s ON c.customer_id=s.customer_id
            GROUP BY c.customer_segment ORDER BY customers DESC
        """)

    def top_customers(self):
        return self.db.fetch_all("""
            SELECT c.customer_name, c.country, c.customer_segment,
                   COALESCE(SUM(CASE WHEN t.payment_status='Paid' THEN t.amount ELSE 0 END),0) lifetime_revenue
            FROM customers c LEFT JOIN transactions t ON c.customer_id=t.customer_id
            GROUP BY c.customer_id,c.customer_name,c.country,c.customer_segment
            ORDER BY lifetime_revenue DESC LIMIT 10
        """)

class RetentionAnalyzer(BaseAnalyzer):
    def analyze(self):
        return self.db.fetch_all("""
            SELECT DATE_FORMAT(signup_date,'%Y-%m') cohort_month, COUNT(*) customers
            FROM customers GROUP BY DATE_FORMAT(signup_date,'%Y-%m')
            ORDER BY cohort_month
        """)
