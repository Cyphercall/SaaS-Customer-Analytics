import csv
from pathlib import Path

class CSVDataLoader:
    def __init__(self, db, data_dir):
        self.db = db
        self.data_dir = Path(data_dir)

    def _rows(self, filename):
        with (self.data_dir / filename).open(encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))

    def load_all(self):
        customers = self._rows("customers.csv")
        subscriptions = self._rows("subscriptions.csv")
        transactions = self._rows("transactions.csv")
        self.db.execute_many(
            """INSERT INTO customers
            (customer_id,customer_name,email,country,signup_date,customer_segment)
            VALUES (%s,%s,%s,%s,%s,%s)
            ON DUPLICATE KEY UPDATE customer_name=VALUES(customer_name),
            country=VALUES(country), customer_segment=VALUES(customer_segment)""",
            [(r["customer_id"],r["customer_name"],r["email"],r["country"],r["signup_date"],r["customer_segment"]) for r in customers]
        )
        self.db.execute_many(
            """INSERT INTO subscriptions
            (subscription_id,customer_id,subscription_plan,start_date,end_date,
             subscription_status,monthly_revenue,cancellation_reason)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
            ON DUPLICATE KEY UPDATE subscription_status=VALUES(subscription_status),
            end_date=VALUES(end_date), monthly_revenue=VALUES(monthly_revenue)""",
            [(r["subscription_id"],r["customer_id"],r["subscription_plan"],r["start_date"],r["end_date"] or None,r["subscription_status"],r["monthly_revenue"],r["cancellation_reason"] or None) for r in subscriptions]
        )
        self.db.execute_many(
            """INSERT INTO transactions
            (transaction_id,customer_id,transaction_date,amount,payment_status)
            VALUES (%s,%s,%s,%s,%s)
            ON DUPLICATE KEY UPDATE amount=VALUES(amount), payment_status=VALUES(payment_status)""",
            [(r["transaction_id"],r["customer_id"],r["transaction_date"],r["amount"],r["payment_status"]) for r in transactions]
        )
        return {"customers":len(customers),"subscriptions":len(subscriptions),"transactions":len(transactions)}
