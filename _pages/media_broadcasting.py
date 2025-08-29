import streamlit as st
import pandas as pd
from datetime import datetime
from utils.db_connection import execute_query
from utils.cricbuzz_api import api

def show_media_broadcasting():
    st.title("📺 Sports Media & Broadcasting Hub")
    st.markdown("Real-time match updates and analysis for commentary teams")
    st.markdown("---")
    
    tab1, tab2, tab3 = st.tabs(["🔴 Live Updates", "📊 Pre-Match Analysis", "🎤 Commentary Tools"])
    
    with tab1:
        st.subheader("🔴 Real-Time Match Updates")
        
        if st.button("🔄 Refresh Live Data"):
            with st.spinner("Fetching live updates..."):
                live_matches = api.get_matches_list("recent")
            
            if live_matches:
                st.success("✅ Live data connected")
                st.json(str(live_matches)[:500] + "..." if len(str(live_matches)) > 500 else str(live_matches))
            else:
                st.info("📡 No live matches currently available")
    
    with tab2:
        st.subheader("📊 Pre-Match Analysis Dashboard")
        
        # Get recent matches for analysis
        matches_df = execute_query("SELECT * FROM matches ORDER BY date DESC LIMIT 10")
        
        if matches_df is not None and len(matches_df) > 0:
            st.dataframe(matches_df, use_container_width=True)
        else:
            st.info("Add match data to see pre-match analysis")
    
    with tab3:
        st.subheader("🎤 Commentary Support Tools")
        
        player_search = st.text_input("Search Player Stats:", placeholder="Enter player name")
        
        if player_search:
            st.success(f"📊 Showing stats for: {player_search}")
            # Mock player stats
            st.write("**Career Stats:**")
            st.write("• Matches: 156")
            st.write("• Runs: 6834") 
            st.write("• Average: 48.12")
