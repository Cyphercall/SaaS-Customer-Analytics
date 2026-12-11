CREATE DATABASE IF NOT EXISTS saas_analytics
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE saas_analytics;

CREATE TABLE IF NOT EXISTS customers (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    country VARCHAR(60),
    signup_date DATE NOT NULL,
    customer_segment VARCHAR(40)
);

CREATE TABLE IF NOT EXISTS subscriptions (
    subscription_id INT PRIMARY KEY,
    customer_id INT NOT NULL,
    subscription_plan VARCHAR(40) NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NULL,
    subscription_status ENUM('Active','Churned') NOT NULL,
    monthly_revenue DECIMAL(10,2) NOT NULL DEFAULT 0,
    cancellation_reason VARCHAR(80),
    CONSTRAINT fk_subscription_customer FOREIGN KEY (customer_id)
      REFERENCES customers(customer_id)
);

CREATE TABLE IF NOT EXISTS transactions (
    transaction_id INT PRIMARY KEY,
    customer_id INT NOT NULL,
    transaction_date DATE NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    payment_status ENUM('Paid','Failed') NOT NULL,
    CONSTRAINT fk_transaction_customer FOREIGN KEY (customer_id)
      REFERENCES customers(customer_id)
);

CREATE INDEX idx_customers_signup ON customers(signup_date);
CREATE INDEX idx_subscriptions_status ON subscriptions(subscription_status);
CREATE INDEX idx_subscriptions_plan ON subscriptions(subscription_plan);
CREATE INDEX idx_transactions_date ON transactions(transaction_date);
