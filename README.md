# AI-Sales-Analytics-Future-Forecasting-Dashboard
AI-powered sales analytics dashboard with 24-month forecasting and Gemini AI Q&amp;A.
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

⚙️ Installation
1. Clone the repository
git clone YOUR_GITHUB_REPOSITORY_URL

Move into the project directory:

cd AI-Sales-Analytics
2. Create a virtual environment

Windows:

python -m venv venv

Activate it:

venv\Scripts\activate
3. Install dependencies
pip install -r requirements.txt
🔑 Google Gemini API Setup

The application uses Google Gemini to provide AI analysis and interactive Q&A.

Create the following folder:

.streamlit

Inside it create:

secrets.toml

Add your Gemini API key:

GOOGLE_API_KEY = "YOUR_GEMINI_API_KEY"
⚠️ Important

Never upload secrets.toml to GitHub.

The .gitignore file in this project prevents the secret file from being committed.

▶️ Running the Application

From the project directory run:

streamlit run app.py

Streamlit will open the dashboard in your browser.

📊 Forecast Data

The application currently uses:

superstore_sales_forecast.csv

The dataset contains 24 monthly forecast records with the following columns:

Column	Description
Date	Forecast month
Predicted_Sales	Predicted sales value
Lower_Confidence_Bound	Lower forecast boundary
Upper_Confidence_Bound	Upper forecast boundary

The current forecast covers:

January 2026 through December 2027.

🧠 How the AI Works

The application sends the forecast data to Google Gemini.

The workflow is:

Sales Forecast Data
        ↓
Pandas DataFrame
        ↓
24-Month Forecast
        ↓
Google Gemini
        ↓
AI Business Analysis
        ↓
Interactive AI Q&A

The AI is instructed to use the actual forecast values when answering questions.

🔮 Future Improvements

Potential future improvements include:

Historical sales analysis
Interactive date filtering
Product-level forecasting
Category-level forecasting
Regional sales analysis
Automated anomaly detection
Revenue forecasting
Profit forecasting
AI-generated sales reports
Downloadable PDF reports
Interactive dashboards
Cloud deployment
Real-time database integration
👨‍💻 Author

Aditya Singh Bisht

AI Sales Analytics & Future Forecasting Dashboard

⭐ Project Goal

The goal of this project is to combine traditional sales forecasting with generative AI to create a dashboard that not only predicts future sales but also explains the predictions and allows users to interact with the data using natural language.


---

## Step 6 — One important correction before GitHub

There's one thing I want to make sure we don't accidentally document incorrectly.

Your **current Streamlit app is reading an already-generated 24-month forecast CSV**. Prophet was used to create that forecast, but the current `app.py` isn't necessarily running Prophet itself.

So your README can say Prophet was used for the forecasting pipeline, which is accurate, but we **don't need to put `prophet` in `requirements.txt` unless your current `app.py` actually imports it**.

For now your `requirements.txt` should remain:

```text id="4n6v6y"
streamlit
pandas
langchain-google-genai
