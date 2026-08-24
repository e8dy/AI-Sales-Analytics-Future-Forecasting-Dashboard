import streamlit as st
import pandas as pd
from langchain_google_genai import ChatGoogleGenerativeAI

# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI Sales Analytics & Future Forecasting Dashboard")


# ============================================================
# 2. LOAD API KEY
# ============================================================

api_key = st.secrets["GOOGLE_API_KEY"]


# ============================================================
# 3. LOAD 24-MONTH FORECAST
# ============================================================

file_path = "superstore_sales_forecast.csv"

df = pd.read_csv(file_path)

df["Date"] = pd.to_datetime(df["Date"])


# ============================================================
# 4. DISPLAY FORECAST DATA
# ============================================================

st.subheader("🔮 24-Month Sales Forecast")

st.dataframe(
    df,
    use_container_width=True
)


# ============================================================
# 5. FORECAST CHART
# ============================================================

st.subheader("📈 Predicted Sales")

st.line_chart(
    df.set_index("Date")["Predicted_Sales"]
)


# ============================================================
# 6. BASIC FORECAST METRICS
# ============================================================

total_forecast = df["Predicted_Sales"].sum()

average_forecast = df["Predicted_Sales"].mean()

highest_month = df.loc[
    df["Predicted_Sales"].idxmax()
]

lowest_month = df.loc[
    df["Predicted_Sales"].idxmin()
]


col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Forecasted Sales",
        f"${total_forecast:,.0f}"
    )

with col2:
    st.metric(
        "Average Monthly Sales",
        f"${average_forecast:,.0f}"
    )

with col3:
    st.metric(
        "Highest Forecast",
        f"${highest_month['Predicted_Sales']:,.0f}"
    )

with col4:
    st.metric(
        "Lowest Forecast",
        f"${lowest_month['Predicted_Sales']:,.0f}"
    )


# ============================================================
# 7. GEMINI AI
# ============================================================

# ============================================================
# 7. GEMINI AI MODEL
# ============================================================

llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    google_api_key=api_key,
    temperature=0.2
)


# ============================================================
# 8. PREPARE FORECAST DATA FOR AI
# ============================================================

forecast_text = df.to_string(index=False)


# ============================================================
# 9. AI FORECAST ANALYSIS
# ============================================================

st.subheader("🤖 AI Forecast Analysis")

if st.button("Generate AI Forecast Analysis"):

    prompt = f"""
You are an expert business sales analyst.

Analyze this 24-month sales forecast:

{forecast_text}

Give a concise but useful business analysis containing:

1. Overall sales trend
2. Highest predicted month
3. Lowest predicted month
4. Growth or decline between 2026 and 2027
5. Important seasonal patterns
6. Business risks
7. Business opportunities
8. Inventory and sales recommendations

Use ONLY the numbers provided.

Do not invent historical sales data.

Format the response using Markdown headings and bullet points.
"""

    with st.spinner("🤖 Gemini is analyzing the forecast..."):

        response = llm.invoke(prompt)

        # Handle Gemini's response format
        if isinstance(response.content, str):
            ai_analysis = response.content
        else:
            ai_analysis = ""

            for item in response.content:
                if isinstance(item, dict) and item.get("type") == "text":
                    ai_analysis += item.get("text", "")

    st.markdown(ai_analysis)


# ============================================================
# 10. AI Q&A
# ============================================================

# ============================================================
# 10. AI Q&A
# ============================================================

st.subheader("💬 Ask AI About Your Sales Forecast")

st.write(
    "Ask Gemini any question about the 24-month sales forecast."
)


with st.form("ai_question_form"):

    user_question = st.text_input(
        "Your question:",
        placeholder="Example: Which month should I prepare the most inventory for?"
    )

    submitted = st.form_submit_button("🤖 Ask AI")


if submitted:

    if user_question.strip() == "":
        st.warning("Please enter a question first.")

    else:

        qa_prompt = f"""
You are an AI business sales analyst.

You have access to the following 24-month sales forecast:

{forecast_text}

The user has asked:

"{user_question}"

Answer the user's question using the forecast data.

Rules:

- Use the actual forecast numbers when relevant.
- Do not invent data.
- If the question asks for a comparison, calculate the comparison using
  the available forecast data.
- If the question is about inventory, sales strategy, risks, or opportunities,
  give practical business advice.
- Keep the answer clear and concise.
- Use Markdown formatting.
"""

        with st.spinner("🤖 Gemini is thinking..."):

            response = llm.invoke(qa_prompt)

            # Extract actual text from Gemini response
            if isinstance(response.content, str):

                answer = response.content

            else:

                answer = ""

                for item in response.content:

                    if (
                        isinstance(item, dict)
                        and item.get("type") == "text"
                    ):
                        answer += item.get("text", "")

        st.markdown("### 🤖 AI Answer")

        st.markdown(answer)