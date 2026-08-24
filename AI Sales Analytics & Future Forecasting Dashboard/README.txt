# 📊 AI Sales Analytics & Future Forecasting Dashboard

An AI-powered sales analytics dashboard built with **Python, Streamlit, Pandas, Prophet, and Google Gemini**.

The application analyzes sales forecasts, visualizes future sales trends, and allows users to ask an AI assistant questions about the forecast.

---

## 🚀 Features

### 🔮 24-Month Sales Forecast

The dashboard provides a 24-month future sales forecast from:

**January 2026 → December 2027**

The forecast includes:

- Predicted sales
- Lower confidence bound
- Upper confidence bound
- Monthly forecast visualization

---

### 📈 Sales Analytics

The dashboard calculates important forecast metrics including:

- Total forecasted sales
- Average monthly sales
- Highest predicted sales month
- Lowest predicted sales month

---

### 🤖 AI-Powered Forecast Analysis

Google Gemini analyzes the forecast and provides business-focused insights.

The AI analyzes:

- Overall sales trends
- Highest and lowest sales periods
- Growth and decline
- Seasonal patterns
- Business risks
- Business opportunities
- Inventory planning
- Sales recommendations

---

### 💬 AI Sales Q&A

Users can ask questions directly to the AI about the forecast.

Example questions:

> Which month has the highest predicted sales?

> Which months should I prepare the most inventory for?

> Compare 2026 and 2027.

> What are the biggest risks in 2027?

> What should the business do during low-sales months?

The AI uses the actual forecast data when answering questions.

---

## 🛠️ Technologies Used

- **Python**
- **Streamlit**
- **Pandas**
- **Google Gemini**
- **LangChain Google GenAI**
- **Prophet** for forecasting
- **Git & GitHub**

---

## 📁 Project Structure

```text
AI-Sales-Analytics/
│
├── app.py
├── superstore_sales_forecast.csv
├── requirements.txt
├── README.md
├── .gitignore
│
└── .streamlit/
    └── secrets.toml