# InsightFlow 📊

**An AI-powered data analytics platform built with Python, FastAPI and Streamlit.**

InsightFlow helps users upload CSV datasets, analyse business performance and generate meaningful insights through an interactive analytics dashboard.

## Project Overview

InsightFlow was developed to simplify data analysis by combining Python-based data processing with an interactive dashboard and an OpenAI API integration.

Users can upload sales datasets and receive useful information about revenue, products, sales performance and missing data.

## Features

- **CSV Upload:** Upload and process CSV datasets.
- **Data Analysis:** Automatically calculate dataset statistics and business metrics.
- **Revenue Analysis:** Calculate total revenue and units sold.
- **Product Performance:** Identify the highest-revenue product and compare product revenue.
- **Interactive Dashboard:** View analytics and visualisations using Streamlit and Plotly.
- **AI Integration:** OpenAI API integration through the FastAPI backend for generating business insights.
- **Backend API:** REST API endpoints built with FastAPI.

*Note: Live AI-generated insights require an OpenAI API key and available API credits.*

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | Backend API |
| Pandas | Data processing and analysis |
| Streamlit | Interactive dashboard |
| Plotly | Data visualisation |
| OpenAI API | AI-powered business insights |
| Git & GitHub | Version control |

## Project Structure

```text
InsightFlow/
│
├── backend/
│   ├── main.py
│   ├── routes/
│   └── services/
│
├── frontend/
│   └── app.py
│
├── tests/
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/InsightFlow.git
cd InsightFlow
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
```

Keep your API key private. Never upload your `.env` file to GitHub.

### 5. Start the backend

```bash
uvicorn backend.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### 6. Start the dashboard

Open a second terminal:

```bash
cd frontend
streamlit run app.py
```

The dashboard will open in your browser.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/health` | Backend health check |
| POST | `/api/upload` | Upload a CSV dataset |
| POST | `/api/analyze` | Analyse a CSV dataset |
| POST | `/api/ai-insights` | Generate AI business insights |

## Example Dataset

InsightFlow can analyse sales datasets containing columns such as:

- `product`
- `category`
- `quantity`
- `price`

For datasets containing `quantity` and `price`, the application calculates revenue using:

```python
revenue = quantity * price
```

## Future Improvements

- Deploy the application online.
- Add database persistence for analysis history.
- Improve AI-generated recommendations.
- Add user authentication.
- Support additional dataset formats.
- Expand automated testing.

## Author

Developed as a personal portfolio project to demonstrate skills in Python development, data analysis, API development and interactive dashboard design.

**Project:** InsightFlow  
**Status:** Development and deployment in progress.