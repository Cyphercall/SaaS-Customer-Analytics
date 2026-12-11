# 📊 SaaS Customer Churn & Revenue Intelligence Platform

A data analytics project built to analyze SaaS customer behavior, subscription performance, revenue trends, and customer churn using **Python, MySQL, Flask, and Chart.js**.

The project transforms raw customer, subscription, and transaction data into meaningful business insights through an interactive web dashboard.

---

## 🚀 Project Overview

The **SaaS Customer Churn & Revenue Intelligence Platform** helps businesses understand their subscription performance and identify important customer and revenue trends.

It provides insights into:

- 💰 Monthly Recurring Revenue (MRR)
- 📈 Annual Recurring Revenue (ARR)
- 👥 Total and active customers
- 📉 Customer churn rate
- 💳 Revenue by subscription plan
- 📊 Monthly revenue trends
- 🔍 Customer segmentation
- 🏆 Top customers by revenue

The dashboard presents these insights in a simple, clean, and easy-to-understand format.

---

## ✨ Key Features

### 📌 Business Performance Dashboard
- View important business KPIs.
- Track MRR and ARR.
- Monitor total customers and active subscriptions.
- Understand the overall churn rate.

### 💰 Revenue Analysis
- Analyze monthly revenue trends.
- Compare revenue across subscription plans.
- Monitor collected transaction revenue.

### 👥 Customer Analysis
- Understand customer segments.
- Identify top customers.
- Analyze customer subscription information.

### 📉 Churn Analysis
- Calculate the overall churn rate.
- Analyze churn across subscription plans.
- Track monthly churn trends.

### 🗄️ Database Management
- MySQL database integration.
- Structured relational database.
- SQL queries for business analysis.
- CSV-based data import.

### 🧪 Testing
- Unit tests for analytical calculations using Pytest.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and business logic |
| MySQL | Database management |
| SQL | Data querying and analysis |
| Flask | Backend web framework |
| Pandas | Data manipulation |
| HTML5 | Webpage structure |
| CSS3 | Dashboard styling |
| JavaScript | Dashboard interactivity |
| Chart.js | Data visualization |
| Pytest | Unit testing |
| VS Code | Development environment |

---

## 📂 Project Structure

```text
SaaS-Customer-Analytics/
│
├── data/
│   ├── customers.csv
│   ├── subscriptions.csv
│   └── transactions.csv
│
├── database/
│   ├── schema.sql
│   └── queries.sql
│
├── src/
│   ├── __init__.py
│   ├── database.py
│   ├── data_loader.py
│   └── analyzers.py
│
├── dashboard/
│   ├── templates/
│   │   └── index.html
│   │
│   └── static/
│       ├── css/
│       │   └── style.css
│       │
│       └── js/
│           └── dashboard.js
│
├── tests/
│   └── test_analyzers.py
│
├── app.py
├── config.py
├── load_data.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Cyphercall/SaaS-Customer-Analytics
```

Move into the project directory:

```bash
cd SaaS-Customer-Analytics
```

### 2️⃣ Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### 3️⃣ Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4️⃣ Configure MySQL Database

1. Open MySQL Workbench.
2. Connect to your local MySQL server.
3. Open `database/schema.sql`.
4. Execute the SQL script.
5. Confirm that the `saas_analytics` database and its tables have been created.

### 5️⃣ Configure Environment Variables

Create a `.env` file in the project's root directory.

Copy the configuration from `.env.example`:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=saas_analytics
FLASK_SECRET_KEY=your_random_secret
```

Replace `your_mysql_password` with your actual MySQL password.

**Important:** Never upload your `.env` file or database password to GitHub.

### 6️⃣ Load Dataset into MySQL

Run:

```bash
python load_data.py
```

This imports the CSV datasets into the MySQL database.

### 7️⃣ Run the Flask Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

Your SaaS analytics dashboard should now be available locally.

---

## 📊 Dashboard Preview



---

## 🧪 Run Unit Tests

Execute the following command:

```bash
python -m pytest -q
```

This runs the project's unit tests for analytical calculations.

---

## 📈 Business Insights

This project demonstrates how data analytics can support SaaS business decisions.

| Business Metric | Purpose |
|---|---|
| MRR | Measures monthly recurring subscription revenue |
| ARR | Estimates annual recurring subscription revenue |
| Churn Rate | Measures the proportion of subscriptions marked as churned |
| Active Customers | Tracks customers with active subscriptions |
| Revenue by Plan | Identifies revenue contribution by subscription plan |
| Top Customers | Highlights customers contributing the most revenue |

*Note: The included dataset is synthetic and intended for demonstration and learning. The current churn rate is calculated across the complete dataset rather than as a monthly churn rate.*

---

## 🎯 Learning Outcomes

Through this project, I explored:

- Python programming and Object-Oriented Programming concepts.
- MySQL database design and integration.
- SQL joins, aggregations, grouping, and analytical queries.
- Data cleaning and transformation.
- Business KPI calculations.
- Flask-based web application development.
- Interactive dashboard development.
- Data visualization using Chart.js.
- Unit testing with Pytest.
- Git and GitHub project management.

---

## 🔮 Future Improvements

- 📅 Add date-range filters.
- 📊 Implement cohort-based customer retention analysis.
- 🔎 Add advanced customer segmentation.
- 📉 Implement accurate monthly churn calculations.
- 📤 Add downloadable analytical reports.
- 🔐 Introduce user authentication.
- ☁️ Deploy the application to a cloud platform.

---

## 👨‍💻 Author

Raman Zanwar

Aspiring Data Analyst / Business Analyst

This project was developed to demonstrate practical skills in data analytics, SQL, Python, business intelligence, and interactive dashboard development.

---

⭐ If you find this project useful, consider giving the repository a star!

