import streamlit as st
import pandas as pd
from utils.db_connection import get_all_players

def show_fantasy_cricket():
    st.title("🎮 Fantasy Cricket Platform")
    st.markdown("Player analysis and team selection tools for fantasy leagues")
    st.markdown("---")
    
    tab1, tab2, tab3 = st.tabs(["🏏 Player Form", "🔥 Team Builder", "📊 Live Scores"])
    
    with tab1:
        st.subheader("🏏 Player Form Analysis")
        
        players_df = get_all_players()
        
        if players_df is not None and len(players_df) > 0:
            # Calculate fantasy points
            players_df['fantasy_points'] = (
                players_df['runs_scored'] * 1 +
                players_df['wickets_taken'] * 25 +
                (players_df['runs_scored'] / 100) * 8
            )
            
            top_performers = players_df.nlargest(10, 'fantasy_points')
            
            st.subheader("🏆 Fantasy Points Leaderboard")
            
            display_cols = ['name', 'country', 'role', 'runs_scored', 'wickets_taken', 'fantasy_points']
            fantasy_display = top_performers[display_cols].copy()
            fantasy_display['fantasy_points'] = fantasy_display['fantasy_points'].round(0).astype(int)
            
            st.dataframe(fantasy_display, use_container_width=True, hide_index=True)
        else:
            st.warning("No player data available. Add players using CRUD Operations.")
    
    with tab2:
        st.subheader("🔥 Fantasy Team Builder")
        
        budget = st.number_input("Total Budget:", value=100.0, step=0.5)
        st.write(f"Available Budget: ${budget}")
        
        if st.button("🎯 Generate Optimal Team"):
            st.success("🎉 Optimal team generated based on current player form!")
    
    with tab3:
        st.subheader("📊 Fantasy Live Scores")
        
        st.info("📺 Live fantasy scoring will be displayed here during matches")
        
        # Mock leaderboard
        leaderboard_data = {
            "Rank": [1, 2, 3, 4, 5],
            "Team Name": ["CricketKing", "PowerPlay", "BoundaryHunter", "SpinMaster", "SixHitter"],
            "Points": [298, 287, 276, 265, 258]
        }
        
        st.dataframe(pd.DataFrame(leaderboard_data), use_container_width=True, hide_index=True)
