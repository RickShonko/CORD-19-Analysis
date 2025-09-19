# CORD-19 Data Analysis and Streamlit Application

This project analyzes the CORD-19 dataset containing metadata about COVID-19 research papers and provides an interactive Streamlit application to explore the data.

## Project Structure

- `data_analysis.py`: Script to load, clean, and analyze the data
- `app.py`: Streamlit application for interactive data exploration
- `requirements.txt`: Python dependencies
- `README.md`: Project documentation

## Setup Instructions

1. Download the `metadata.csv` file from the [CORD-19 dataset on Kaggle](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) and place it in the project directory.

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt

3. Run the data analysis script to process the data:
    ```bash
    python data_analysis.py

4. Launch the streamlit application:
    ```bash
    streamlit run app.py