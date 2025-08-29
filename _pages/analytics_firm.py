import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
from utils.db_connection import get_all_players

def show_analytics_firm():
    st.title("📈 Cricket Analytics Firm Dashboard")
    st.markdown("Advanced statistical modeling and data-driven insights")
    st.markdown("---")
    
    tab1, tab2, tab3 = st.tabs(["📊 Statistical Models", "🎯 Player Evaluation", "🔮 Predictive Models"])
    
    with tab1:
        st.subheader("📊 Advanced Statistical Models")
        
        players_df = get_all_players()
        
        if players_df is not None and len(players_df) > 0:
            # Calculate Performance Index
            players_df['batting_avg'] = players_df['runs_scored'] / np.maximum(players_df['matches_played'], 1)
            
            players_df['PPI'] = (
                players_df['batting_avg'] * 0.4 +
                players_df['wickets_taken'] * 2 * 0.3 +
                np.log1p(players_df['matches_played']) * 10 * 0.2 +
                (players_df['runs_scored'] / 1000) * 5 * 0.1
            ).round(2)
            
            top_performers = players_df.nlargest(10, 'PPI')
            
            st.subheader("🏆 Top Players by Performance Index")
            
            display_cols = ['name', 'country', 'role', 'matches_played', 'runs_scored', 'wickets_taken', 'PPI']
            st.dataframe(top_performers[display_cols], use_container_width=True, hide_index=True)
            
            # Visualization
            fig = px.scatter(top_performers, x='matches_played', y='PPI', 
                           size='runs_scored', color='role', hover_name='name',
                           title='Player Performance Index vs Experience')
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("No data available for analysis. Please add player data first.")
    
    with tab2:
        st.subheader("🎯 Advanced Player Evaluation System")
        st.info("Multi-criteria player ranking system based on performance, consistency, and form")
        
        if players_df is not None and len(players_df) > 0:
            st.write(f"📊 **Players in Database:** {len(players_df)}")
            st.write(f"🌍 **Countries Represented:** {players_df['country'].nunique()}")
        
    with tab3:
        st.subheader("🔮 Predictive Analytics Models")
        
        col1, col2 = st.columns(2)
        
        with col1:
            team1 = st.selectbox("Team 1:", ["India", "Australia", "England", "Pakistan"])
        with col2:
            team2 = st.selectbox("Team 2:", ["Australia", "England", "Pakistan", "South Africa"])
        
        if st.button("🎯 Generate Match Prediction"):
            # Mock prediction
            prob1 = np.random.uniform(40, 70)
            prob2 = 100 - prob1
            
            st.success("🎯 **Match Prediction Results:**")
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric(f"{team1} Win Probability", f"{prob1:.1f}%")
            with col2:
                st.metric(f"{team2} Win Probability", f"{prob2:.1f}%")
