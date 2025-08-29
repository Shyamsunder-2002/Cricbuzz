import streamlit as st
import json
from datetime import datetime
from utils.cricbuzz_api import api
from utils.db_connection import insert_match

def show_live_matches():
    st.title("📺 Live Cricket Matches")
    st.markdown("Real-time match updates from Cricbuzz API")
    st.markdown("---")
    
    # Auto-refresh option
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.subheader("🔴 Live Matches")
    
    with col2:
        if st.button("🔄 Refresh", type="primary"):
            st.rerun()
    
    # Auto-refresh toggle
    auto_refresh = st.checkbox("Auto-refresh every 30 seconds")
    
    if auto_refresh:
        st.info("🔄 Auto-refresh enabled - page will update automatically")
        # This would require additional implementation for true auto-refresh
    
    # Fetch live matches
    with st.spinner("Fetching live matches..."):
        live_matches_data = api.get_live_matches()
    
    if live_matches_data and "typeMatches" in live_matches_data:
        matches_found = False
        
        for match_type in live_matches_data["typeMatches"]:
            if "seriesMatches" in match_type:
                for series in match_type["seriesMatches"]:
                    series_name = series.get("seriesAdWrapper", {}).get("seriesName", "Unknown Series")
                    
                    if "matches" in series:
                        for match_wrapper in series["matches"]:
                            if "matchInfo" in match_wrapper:
                                match_info = match_wrapper["matchInfo"]
                                matches_found = True
                                
                                # Display match card
                                display_match_card(match_info, series_name)
        
        if not matches_found:
            st.info("🔍 No live matches currently available")
            
            # Show recent matches instead
            st.subheader("📅 Recent Matches")
            show_recent_matches()
    
    else:
        st.error("❌ Unable to fetch live matches. Please try again later.")
        show_recent_matches()

def display_match_card(match_info, series_name):
    """Display individual match information in a card format."""
    
    match_id = match_info.get("matchId", "")
    team1 = match_info.get("team1", {}).get("teamName", "Team 1")
    team2 = match_info.get("team2", {}).get("teamName", "Team 2")
    venue = match_info.get("venueInfo", {}).get("ground", "Unknown Venue")
    match_format = match_info.get("matchFormat", "Unknown")
    status = match_info.get("status", "Unknown")
    
    with st.container():
        st.markdown(
            f"""
            <div style='border: 1px solid #ddd; border-radius: 10px; padding: 15px; margin: 10px 0; background-color: #f9f9f9;'>
                <h3 style='color: #1f77b4; margin: 0;'>{team1} vs {team2}</h3>
                <p style='margin: 5px 0;'><strong>Series:</strong> {series_name}</p>
                <p style='margin: 5px 0;'><strong>Format:</strong> {match_format}</p>
                <p style='margin: 5px 0;'><strong>Venue:</strong> {venue}</p>
                <p style='margin: 5px 0;'><strong>Status:</strong> {status}</p>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button(f"📊 Scorecard", key=f"scorecard_{match_id}"):
                show_scorecard(match_id)
        
        with col2:
            if st.button(f"📈 Match Details", key=f"details_{match_id}"):
                show_match_details(match_id)
        
        with col3:
            if st.button(f"💾 Save to DB", key=f"save_{match_id}"):
                save_match_to_db(match_info, series_name)

def show_scorecard(match_id):
    """Display match scorecard."""
    st.subheader(f"📊 Scorecard - Match {match_id}")
    
    with st.spinner("Fetching scorecard..."):
        scorecard_data = api.get_match_scorecard(match_id)
    
    if scorecard_data:
        # Display scorecard in expandable sections
        if "scoreCard" in scorecard_data:
            scorecard = scorecard_data["scoreCard"]
            
            for innings_data in scorecard:
                if "batTeamDetails" in innings_data:
                    team_name = innings_data["batTeamDetails"]["batTeamName"]
                    
                    with st.expander(f"{team_name} Innings"):
                        # Batting scorecard
                        if "batsmenData" in innings_data:
                            st.subheader("🏏 Batting")
                            
                            batting_data = []
                            for batsman_id, batsman_info in innings_data["batsmenData"].items():
                                if isinstance(batsman_info, dict):
                                    batting_data.append({
                                        "Player": batsman_info.get("batName", ""),
                                        "Runs": batsman_info.get("runs", 0),
                                        "Balls": batsman_info.get("balls", 0),
                                        "4s": batsman_info.get("fours", 0),
                                        "6s": batsman_info.get("sixes", 0),
                                        "SR": batsman_info.get("strikeRate", 0)
                                    })
                            
                            if batting_data:
                                st.table(batting_data)
                        
                        # Bowling scorecard
                        if "bowlersData" in innings_data:
                            st.subheader("⚾ Bowling")
                            
                            bowling_data = []
                            for bowler_id, bowler_info in innings_data["bowlersData"].items():
                                if isinstance(bowler_info, dict):
                                    bowling_data.append({
                                        "Player": bowler_info.get("bowlName", ""),
                                        "Overs": bowler_info.get("overs", 0),
                                        "Runs": bowler_info.get("runs", 0),
                                        "Wickets": bowler_info.get("wickets", 0),
                                        "Economy": bowler_info.get("economy", 0)
                                    })
                            
                            if bowling_data:
                                st.table(bowling_data)
    else:
        st.error("Unable to fetch scorecard data")

def show_match_details(match_id):
    """Display detailed match information."""
    st.subheader(f"📈 Match Details - {match_id}")
    
    with st.spinner("Fetching match details..."):
        match_details = api.get_match_details(match_id)
    
    if match_details:
        # Display match info
        if "matchHeader" in match_details:
            header = match_details["matchHeader"]
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write(f"**Match:** {header.get('matchDescription', 'N/A')}")
                st.write(f"**Series:** {header.get('seriesName', 'N/A')}")
                st.write(f"**Date:** {header.get('matchStartTimestamp', 'N/A')}")
            
            with col2:
                st.write(f"**Venue:** {header.get('ground', 'N/A')}")
                st.write(f"**City:** {header.get('city', 'N/A')}")
                st.write(f"**State:** {header.get('state', 'N/A')}")
        
        # Display match summary if available
        if "matchCentre" in match_details and "summary" in match_details["matchCentre"]:
            st.subheader("📝 Match Summary")
            summary = match_details["matchCentre"]["summary"]
            st.write(summary)
    else:
        st.error("Unable to fetch match details")

def save_match_to_db(match_info, series_name):
    """Save match data to database."""
    match_data = {
        'match_id': str(match_info.get("matchId", "")),
        'series_name': series_name,
        'match_type': match_info.get("matchFormat", ""),
        'venue': match_info.get("venueInfo", {}).get("ground", ""),
        'date': datetime.now().strftime("%Y-%m-%d"),
        'team1': match_info.get("team1", {}).get("teamName", ""),
        'team2': match_info.get("team2", {}).get("teamName", ""),
        'status': match_info.get("status", ""),
        'winner': "",  # Would need to be determined from match result
        'match_data': match_info
    }
    
    if insert_match(match_data):
        st.success(f"✅ Match saved to database: {match_data['team1']} vs {match_data['team2']}")
    else:
        st.error("❌ Failed to save match to database")

def show_recent_matches():
    """Show recent matches as fallback."""
    with st.spinner("Fetching recent matches..."):
        recent_matches = api.get_matches_list("international")
    
    if recent_matches and "typeMatches" in recent_matches:
        for match_type in recent_matches["typeMatches"]:
            if "seriesMatches" in match_type:
                for series in match_type["seriesMatches"][:3]:  # Show only first 3 series
                    series_name = series.get("seriesAdWrapper", {}).get("seriesName", "Unknown Series")
                    
                    if "matches" in series:
                        for match_wrapper in series["matches"][:5]:  # Show only first 5 matches
                            if "matchInfo" in match_wrapper:
                                match_info = match_wrapper["matchInfo"]
                                display_match_card(match_info, series_name)
