# data_analysis.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from datetime import datetime
import re

# style for visualizations
plt.style.use('default')
sns.set_palette("husl")

def load_data(file_path):
    """Load the metadata.csv file into a pandas DataFrame"""
    print("Loading data...")
    df = pd.read_csv(file_path)
    print(f"Data loaded successfully. Shape: {df.shape}")
    return df

def basic_exploration(df):
    """Perform basic data exploration"""
    print("\n=== BASIC DATA EXPLORATION ===")
    
    # DataFrame dimensions
    print(f"DataFrame dimensions: {df.shape[0]} rows, {df.shape[1]} columns")
    
    # Data types
    print("\nData types:")
    print(df.dtypes)
    
    # Check for missing values
    print("\nMissing values in important columns:")
    important_cols = ['title', 'abstract', 'publish_time', 'journal', 'authors', 'source_x']
    missing_values = df[important_cols].isnull().sum()
    print(missing_values)
    
    # Basic statistics for numerical columns
    print("\nBasic statistics:")
    print(df.describe())
    
    return missing_values

def clean_data(df):
    """Clean and prepare the data for analysis"""
    print("\n=== DATA CLEANING ===")
    
    # Create a copy to avoid modifying the original DataFrame
    df_clean = df.copy()
    
    # Handle missing values
    # For title, drop rows with missing titles as they're not useful
    df_clean = df_clean.dropna(subset=['title'])
    
    # For abstract,fill with "No abstract available"
    df_clean['abstract'] = df_clean['abstract'].fillna('No abstract available')
    
    # For publish_time, extract year where possible
    # Convert publish_time to datetime, handling errors
    df_clean['publish_time'] = pd.to_datetime(df_clean['publish_time'], errors='coerce')
    
    # Extract year from publish_time
    df_clean['year'] = df_clean['publish_time'].dt.year
    
    # Fill missing years with mode (most common year)
    mode_year = df_clean['year'].mode()[0]
    df_clean['year'] = df_clean['year'].fillna(mode_year).astype(int)
    
    # For journal, fill with "Unknown"
    df_clean['journal'] = df_clean['journal'].fillna('Unknown')
    
    # Create abstract word count column
    df_clean['abstract_word_count'] = df_clean['abstract'].apply(lambda x: len(str(x).split()))
    
    print(f"Data cleaned. New shape: {df_clean.shape}")
    return df_clean

def analyze_data(df):
    """Perform data analysis and create visualizations"""
    print("\n=== DATA ANALYSIS ===")
    
    # Create visualizations directory if it doesn't exist
    import os
    if not os.path.exists('visualizations'):
        os.makedirs('visualizations')
    
    # 1. Count papers by publication year
    year_counts = df['year'].value_counts().sort_index()
    
    plt.figure(figsize=(12, 6))
    plt.bar(year_counts.index, year_counts.values)
    plt.title('Number of Publications by Year')
    plt.xlabel('Year')
    plt.ylabel('Number of Publications')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('visualizations/publications_by_year.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 2. Identify top journals publishing COVID-19 research
    top_journals = df['journal'].value_counts().head(10)
    
    plt.figure(figsize=(12, 6))
    plt.barh(top_journals.index, top_journals.values)
    plt.title('Top 10 Journals by Number of Publications')
    plt.xlabel('Number of Publications')
    plt.tight_layout()
    plt.savefig('visualizations/top_journals.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 3. Most frequent words in titles
    # Combine all titles
    all_titles = ' '.join(df['title'].dropna().astype(str))
    
    # Clean the text
    all_titles = re.sub(r'[^\w\s]', '', all_titles.lower())
    
    # Generate word cloud
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_titles)
    
    plt.figure(figsize=(12, 6))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.title('Most Frequent Words in Paper Titles')
    plt.tight_layout()
    plt.savefig('visualizations/title_wordcloud.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 4. Distribution of paper counts by source
    top_sources = df['source_x'].value_counts().head(10)
    
    plt.figure(figsize=(12, 6))
    plt.barh(top_sources.index, top_sources.values)
    plt.title('Top 10 Sources by Number of Publications')
    plt.xlabel('Number of Publications')
    plt.tight_layout()
    plt.savefig('visualizations/top_sources.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 5. Abstract word count distribution
    plt.figure(figsize=(12, 6))
    plt.hist(df['abstract_word_count'], bins=50, edgecolor='black')
    plt.title('Distribution of Abstract Word Count')
    plt.xlabel('Word Count')
    plt.ylabel('Frequency')
    plt.tight_layout()
    plt.savefig('visualizations/abstract_wordcount.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print("Visualizations saved to 'visualizations' directory")
    
    return {
        'year_counts': year_counts,
        'top_journals': top_journals,
        'top_sources': top_sources
    }

def main():
    """Main function to run the analysis"""
    # Load the data
    df = load_data('metadata.csv')
    
    # Basic exploration
    missing_values = basic_exploration(df)
    
    # Clean the data
    df_clean = clean_data(df)
    
    # Analyze the data and create visualizations
    analysis_results = analyze_data(df_clean)
    
    # Save the cleaned data
    df_clean.to_csv('cleaned_metadata.csv', index=False)
    print("\nCleaned data saved to 'cleaned_metadata.csv'")
    
    return df_clean, analysis_results

if __name__ == "__main__":
    main()