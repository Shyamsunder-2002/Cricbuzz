import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
from utils.db_connection import execute_query

def show_historical_trends():
    st.title("📈 Historical Match Trends and Predictions")
    st.markdown("Analyze historical cricket data patterns for intelligent match predictions")
    st.markdown("---")
    
    # Date range filter
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start Date", value=pd.to_datetime("2020-01-01"))
    with col2:
        end_date = st.date_input("End Date", value=pd.to_datetime("today"))
    
    # Fetch matches in date range
    query = f"""
        SELECT match_id, series_name, match_type, venue, date, team1, team2, winner, status
        FROM matches
        WHERE date BETWEEN '{start_date}' AND '{end_date}' AND status = 'Complete'
        ORDER BY date DESC
    """
    
    matches_df = execute_query(query)
    
    if matches_df is not None and len(matches_df) > 0:
        # Overview
        st.subheader(f"📊 Matches from {start_date} to {end_date}")
        st.write(f"Total matches: {len(matches_df)}")
        
        # Win percentage per team
        wins = matches_df[matches_df['winner'] != '']
        if len(wins) > 0:
            win_counts = wins['winner'].value_counts()
            
            st.subheader("🏆 Win Percentage by Team")
            fig = px.bar(x=win_counts.index, y=win_counts.values, title='Wins by Team')
            st.plotly_chart(fig, use_container_width=True)
        
        # Display recent matches
        st.subheader("📋 Recent Matches")
        st.dataframe(matches_df.head(10), use_container_width=True)
        
    else:
        st.warning("No matches found for the selected date range.")
        st.info("💡 Add some match data using the CRUD Operations page to see historical trends.")
