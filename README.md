# CST1510_CW2
# CST1510 Coursework 2
# COVID-19 Data Console

**Live app:** https://daniel-cw2-covid.streamlit.app/

## What it does
This application enables users to register and login in order to view the COVID-19 data. Once logged in the user using it is able to look at the data search for certain details and sort the records to make the data clearer.

## Data
Source: https://disease.sh/v3/covid-19/countries
Each row is a country with info on covid-19. I kept 8 columns: country, continent, cases, deaths, recovered, tests, population and active. Any rows that had NA’s in the case or continent column were dropped to keep the data clean. The cleaned up data was then saved as a csv file and loaded into the db.

## How to run it
python -m pip install -r requirements.txt
python fetch_data.py
python load_data.py
streamlit run main.py

## How to test it
python -m pytest
The tests cover user reg, log-in, passwords, db entries, search, update, delete and AI. They also cover how the application handles bad data.

## Project structure
 - 'app_model/': This contains the code to connect to the db, manage users, logins, sessions, records and ai functions
 - 'pages/': This contains the different pages in the streamlit app where users can view and interact with the covid-19 data
 - 'tests/': This contains automated tests for User Accounts, DB records, Security and AI’s
 - 'DATA/:' This stores the raw csv’s and db file’s

 - 'fetch_data.py:' This collects the covid-19 data from the api at disease.sh and cleans it up.

 - 'load_data.py:' This loads the data into the db.

 - 'main.py:' This runs the main streamlit app.

