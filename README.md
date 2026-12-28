<div align="center">

# COVID-19 Data Console
# Live app: https://daniel-cw2-covid.streamlit.app/
**Put it under your # COVID-19 Data Console heading in README.md, then save.**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

[Demo Video] (https://github.com/FearlessDan18/CST1510_CW2/releases/download/v1.0/Video.Project.2.mp4)
<div align="center">
<img src="dashboard.png" alt="Dashboard screenshot" width="800">
</div>

---

## About

# This app allows the user to register and log into the site to see the covid-19 data. The user can then look at the data and search through the data for certain information and sort the info out to make it easier to understand.

## Features

- **Secure login** – Register and Login using bcrypt-hashed passwords
- **SQLite database** – SQLite database with add, edit and delete
- **Data page** – Data page with search and sorting
- **AI chat page** – Dashboard page with figures and charts
- **External data** – Manage page for changing records

## Tech Stack

| Area | Tools |
|---|---|
| Language | 	Python 3.14 |
| Web app | 	Streamlit |
| Database | SQLite |
| Security | bcrypt |
| Data | pandas, requests |
| AI | 	pytest |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/FearlessDan18/CST1510_CW2
cd YOUR-REPO
python -m venv .venv
.venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python fetch_data.py
python load_data.py
streamlit run main.py
```

### Configuration

API keys are stored in `.streamlit/secrets.toml`. **Never commit this file.**

```toml
API_KEY = "your-key-here"
```

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to search and sort the records.
3. Open the **Dashboard** page to see figures and charts.
4. Open the **Manage** page to add, edit or delete records.

<img src="![alt text](image-1.png)" alt="Login page" width="400"> <img src="docs/screenshot-chat.png" alt="Chat AI page" width="400">

## Project Structure

```text
CST1510_CW2/
├── main.py              # Log in and home page
├── pages/
│   ├── 1_Data.py        # View, search and sort
│   ├── 2_Dashboard.py   # Figures and charts
│   └── 3_Manage.py      # Add, edit and delete
├── app_model/
│   ├── db.py            # Database connection
│   ├── schema.py        # Table definitions
│   ├── users.py         # Registration and log in
│   ├── records.py       # Record functions
│   ├── session.py       # Login state
│   └── ai.py            # AI helper (no page in the app yet)
├── tests/
│   └── test_project.py  # Automated tests
├── DATA/                # CSV and database files
├── fetch_data.py        # Downloads and cleans the data
├── load_data.py         # Loads the data into the database
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## Security

- Passwords are hashed and salted using bcrypt.
- The SQL values are passed via parameters.
- The pages check that the user is logged in.
- The database file is not committed to GitHub.

## Deployment (optional)

To deploy on **Streamlit Community Cloud**:

1. Push the repository to GitHub.
2. Create a new app at https://daniel-cw2-covid.streamlit.app/ and select `main.py`.
3. Paste the contents of `secrets.toml` under *Settings → Secrets*.

*If you do not deploy, delete this section and the Live App link above.*

## Author

**Daniel Abraham** · M01096897 · [GitHub](https://github.com/FearlessDan18)
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data:** *disease.sh*
- **Libraries:** [requests](https://docs.python-requests.org/en/latest/index.html),  [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/)
- **Generative AI:** I used Claude for guidance for some parts that were difficult to understand, small code fixes , help with walkthrough tasks  and drafting parts of this README.