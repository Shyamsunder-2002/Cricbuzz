import streamlit as st
import pandas as pd
from datetime import datetime
from utils.db_connection import get_all_players, get_all_matches

def show_home():
    st.title("🏏 CricBuzz LiveStats Dashboard")
    st.markdown("---")
    
    # Welcome section
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("📺", "Live Cricket Analytics", "Real-time Updates")
    
    with col2:
        st.metric("📊", "Player Statistics", "Comprehensive Data")
    
    with col3:
        st.metric("🔍", "SQL Queries", "Custom Analytics")
    
    st.markdown("---")
    
    # Dashboard overview
    st.header("📈 Dashboard Overview")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🎯 Key Features")
        features = [
            "Real-time match updates from Cricbuzz API",
            "Comprehensive player statistics database",
            "Interactive SQL query interface",
            "Full CRUD operations for data management",
            "Live scorecards and match analysis",
            "Historical performance tracking"
        ]
        
        for feature in features:
            st.write(f"• {feature}")
    
    with col2:
        st.subheader("💼 Business Applications")
        applications = [
            "Sports Media & Broadcasting",
            "Fantasy Cricket Platforms", 
            "Cricket Analytics Firms",
            "Educational Institutions",
            "Sports Betting & Predictions"
        ]
        
        for app in applications:
            st.write(f"• {app}")
    
    st.markdown("---")
    
    # Database statistics
    st.header("📊 Database Statistics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    # Get data for statistics
    players_df = get_all_players()
    matches_df = get_all_matches()
    
    with col1:
        player_count = len(players_df) if players_df is not None else 0
        st.metric("👥 Total Players", player_count)
    
    with col2:
        match_count = len(matches_df) if matches_df is not None else 0
        st.metric("🏏 Total Matches", match_count)
    
    with col3:
        if players_df is not None and len(players_df) > 0:
            total_runs = players_df['runs_scored'].sum()
            st.metric("🏃 Total Runs", f"{total_runs:,}")
        else:
            st.metric("🏃 Total Runs", "0")
    
    with col4:
        if players_df is not None and len(players_df) > 0:
            total_wickets = players_df['wickets_taken'].sum()
            st.metric("⚾ Total Wickets", f"{total_wickets:,}")
        else:
            st.metric("⚾ Total Wickets", "0")
    
    # Recent activity
    if matches_df is not None and len(matches_df) > 0:
        st.subheader("🔥 Recent Matches")
        recent_matches = matches_df.head(5)
        
        for _, match in recent_matches.iterrows():
            with st.expander(f"{match['team1']} vs {match['team2']} - {match['date']}"):
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.write(f"**Series:** {match['series_name']}")
                    st.write(f"**Type:** {match['match_type']}")
                
                with col2:
                    st.write(f"**Venue:** {match['venue']}")
                    st.write(f"**Status:** {match['status']}")
                
                with col3:
                    if match['winner']:
                        st.write(f"**Winner:** {match['winner']}")
    else:
        st.info("💡 No match data available. Use CRUD Operations to add some match data!")
    
    # Quick actions - FIXED with session state navigation
    st.markdown("---")
    st.header("⚡ Quick Actions")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("📺 View Live Matches", type="primary"):
            # ✅ FIXED: Use session state instead of st.switch_page
            st.session_state.current_page = "live_matches"
            st.rerun()
    
    with col2:
        if st.button("📊 Player Statistics", type="primary"):
            st.session_state.current_page = "top_stats"
            st.rerun()
    
    with col3:
        if st.button("🔍 Run SQL Queries", type="primary"):
            st.session_state.current_page = "sql_queries"
            st.rerun()
    
    with col4:
        if st.button("⚙️ Manage Data", type="primary"):
            st.session_state.current_page = "crud_operations"
            st.rerun()
    
    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center'>
            <p>🏏 Built with Streamlit and Cricbuzz API</p>
            <p><strong>Made by Shyam Sunder</strong></p>
            <p><small>Last updated: {}</small></p>
        </div>
        """.format(datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
        unsafe_allow_html=True
    )

# If running this file directly
if __name__ == "__main__":
    show_home()
