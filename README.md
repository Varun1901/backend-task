# 🚗 Vehicle Registration Dashboard

This is a Streamlit-based interactive dashboard to visualize and analyze vehicle registration trends across different states and fuel types in India.

## 📌 Project Context

We initially attempted to scrape data from the official **Vahan Dashboard** (https://vahan.parivahan.gov.in/), but due to scraping limitations and data access restrictions, we were unable to retrieve the complete data programmatically.

Therefore, we created a simulated dataset that mimics the structure and insights of the original dashboard — including fields like **State**, **Fuel Type**, **Registration Year**, and **Quarterly Data**.

## 💡 Features

- 📥 Upload Excel file (user-defined or simulated)
- 📍 Filter by **State(s)** and **Fuel Type(s)**
- 📊 Visualizations for:
  - Total Registrations by Fuel Type
  - YoY (Year-over-Year) Growth
  - QoQ (Quarter-over-Quarter) Growth
- 📈 Insights presented through clear bar and line charts
- 🧠 Designed to help **investors** and **analysts** understand trends in vehicle registrations
- 📌 Built entirely with **Python** and **Streamlit**

## 🛠️ Tech Stack

- Python
- Pandas
- Streamlit
- Matplotlib & Plotly (optional for future extensions)

## 🚀 How to Run

1. Clone the repository or download the code.
2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```

## 📎 Sample Dataset

You can use the provided sample Excel file or create your own Excel sheet with the following columns:

- State
- Fuel Type
- Year
- Q1, Q2, Q3, Q4 (registration counts)

## 📬 Contact

If you have any queries or suggestions, feel free to reach out.

---

