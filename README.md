🥗 Personal Nutrition Analytics Dashboard

An end-to-end Python data project that demonstrates **data analysis and interactive visualization** of personal nutrition data using **Pandas**, **Matplotlib/Seaborn**, **Plotly**, and **Streamlit**.

This project shows the full workflow: exploratory data analysis (EDA) → insights → interactive dashboard deployment.

 🚀 Features
- **Explore your nutrition data interactively**:
  - Filter by **Meal Type** and **Date Range**
  - Daily calorie trend line chart
  - Average calories per meal type
  - Top 10 high-calorie foods
  - Protein vs Calories scatter plot with hover info
  - KPI cards for total calories, average protein, top meal, and top food  

- **Static EDA insights** (via `analysis.py`):
  - Dataset preview and summary statistics
  - Static Matplotlib/Seaborn charts to understand trends
  - Quick visualization before building the interactive dashboard

  🛠️ Tech Stack
- Python  
- Pandas  
- NumPy  
- Matplotlib  
- Seaborn  
- Plotly  
- Streamlit 

📂 Project Structure
nutrition-dashboard/
│
├── data/
│ └── nutrition_data.csv     # Dataset
├── app.py                   # Interactive Streamlit dashboard (deployable)
├── analysis.py              # Static EDA & visualizations
├── requirements.txt         # Project dependencies
├── README.md                # Documentation
└── screenshots/
  └── screenshots_dashboard_overview1.png          
  └── screenshots_filtered_view.png          
  └── screenshots_protein_vs_calories.png 

 **Explanation:**
- `analysis.py` – Used for exploratory data analysis (EDA). Produces static charts and summary stats to understand the dataset.  
- `app.py` – Interactive dashboard for visualizing nutrition data. Includes KPI cards, interactive Plotly charts, and filters. Deployable via Streamlit Cloud.  

> **Note:** The dashboard runs independently; `analysis.py` is optional but recommended for showing the EDA workflow.

⚙️ Installation
1. Clone the repository:
```bash
git clone https://github.com/Palakhiranwar/nutrition-dashboard.git
cd nutrition-dashboard

2.Install dependencies:
pip install -r requirements.txt


▶️ Run the Dashboard Locally
streamlit run app.py
Open in your browser:
http://localhost:8501

🌐 Live Dashboard
Try it online:
https://nutrition-dashboard-yourname.streamlit.app

📸 Dashboard Preview
![Full Dashboard](acreenshots/screenshots_dashboard_overview1.png)
![Protein vs Calories](screenshots/screenshots_protein_vs_calories.png)
![Filtered View](screenshots/shots_filtered_view.png)

📈 Future Improvements
-Add weekly and monthly trend analysis
-Allow user-uploaded datasets
-Add additional nutrition KPIs and charts
-Improve dashboard styling and interactivity

📜 License
Open-source and available for learning and portfolio use.