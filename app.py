# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import re
from datetime import datetime

#`page configuration
st.set_page_config(
    page_title="CORD-19 Data Explorer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Title and description
st.title("CORD-19 Data Explorer")
st.write("""
This application provides an interactive exploration of the CORD-19 dataset, 
which contains metadata about COVID-19 research papers.
""")

# Load the data
@st.cache_data
def load_data():
    try:
        df = pd.read_csv('cleaned_metadata.csv')
        return df
    except FileNotFoundError:
        st.error("Cleaned data not found. Please run data_analysis.py first.")
        return None

df = load_data()

if df is not None:
    # Sidebar for filters
    st.sidebar.header("Filters")
    
    # Year range selector
    min_year = int(df['year'].min())
    max_year = int(df['year'].max())
    year_range = st.sidebar.slider(
        "Select year range",
        min_year, max_year, (min_year, max_year)
    )
    
    # Journal selector
    journals = ['All'] + sorted(df['journal'].unique().tolist())
    selected_journal = st.sidebar.selectbox("Select journal", journals)
    
    # Source selector
    sources = ['All'] + sorted(df['source_x'].dropna().unique().tolist())
    selected_source = st.sidebar.selectbox("Select source", sources)
    
    # Apply filters
    filtered_df = df[
        (df['year'] >= year_range[0]) & 
        (df['year'] <= year_range[1])
    ]
    
    if selected_journal != 'All':
        filtered_df = filtered_df[filtered_df['journal'] == selected_journal]
    
    if selected_source != 'All':
        filtered_df = filtered_df[filtered_df['source_x'] == selected_source]
    
    # Display dataset info
    st.header("Dataset Overview")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Papers", len(df))
    col2.metric("Filtered Papers", len(filtered_df))
    col3.metric("Time Range", f"{min_year} - {max_year}")
    
    # Display filtered data
    st.subheader("Filtered Data")
    st.dataframe(filtered_df[['title', 'journal', 'year', 'source_x']].head(10))
    
    # Visualizations
    st.header("Visualizations")
    
    # Create tabs for different visualizations
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Publications Over Time", 
        "Top Journals", 
        "Title Word Cloud",
        "Top Sources",
        "Abstract Length"
    ])
    
    with tab1:
        st.subheader("Publications by Year")
        year_counts = filtered_df['year'].value_counts().sort_index()
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.bar(year_counts.index, year_counts.values)
        ax.set_title('Number of Publications by Year')
        ax.set_xlabel('Year')
        ax.set_ylabel('Number of Publications')
        plt.xticks(rotation=45)
        st.pyplot(fig)
    
    with tab2:
        st.subheader("Top Journals")
        top_journals = filtered_df['journal'].value_counts().head(10)
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.barh(top_journals.index, top_journals.values)
        ax.set_title('Top 10 Journals by Number of Publications')
        ax.set_xlabel('Number of Publications')
        st.pyplot(fig)
    
    with tab3:
        st.subheader("Most Frequent Words in Titles")
        # Combine all titles
        all_titles = ' '.join(filtered_df['title'].dropna().astype(str))
        
        # Clean the text
        all_titles = re.sub(r'[^\w\s]', '', all_titles.lower())
        
        # Generate word cloud
        wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_titles)
        
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.imshow(wordcloud, interpolation='bilinear')
        ax.axis('off')
        ax.set_title('Most Frequent Words in Paper Titles')
        st.pyplot(fig)
    
    with tab4:
        st.subheader("Top Sources")
        top_sources = filtered_df['source_x'].value_counts().head(10)
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.barh(top_sources.index, top_sources.values)
        ax.set_title('Top 10 Sources by Number of Publications')
        ax.set_xlabel('Number of Publications')
        st.pyplot(fig)
    
    with tab5:
        st.subheader("Abstract Word Count Distribution")
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.hist(filtered_df['abstract_word_count'], bins=50, edgecolor='black')
        ax.set_title('Distribution of Abstract Word Count')
        ax.set_xlabel('Word Count')
        ax.set_ylabel('Frequency')
        st.pyplot(fig)
    
    # Show raw data option
    if st.checkbox("Show raw data"):
        st.subheader("Raw Data")
        st.dataframe(filtered_df)

else:
    st.info("Please run data_analysis.py first to process the data.")