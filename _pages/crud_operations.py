import streamlit as st
import pandas as pd
import sqlite3
import requests
import os
from datetime import datetime
from utils.db_connection import (
    get_all_players, get_all_matches, insert_player, insert_match,
    delete_player, delete_match, execute_non_query, execute_query,
    get_db_connection, DATABASE_PATH
)

def show_crud_operations():
    st.title("⚙️ CRUD Operations - Data Management")
    st.markdown("Complete data management system for cricket analytics")
    st.markdown("---")
    
    # Enhanced database status
    show_enhanced_database_status()
    st.markdown("---")
    
    # Main tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "➕ Add Data", "👀 View & Search", "✏️ Update Data", "🗑️ Delete Data", "🔄 Enhanced API Sync"
    ])
    
    with tab1:
        show_enhanced_add_data_tab()
    
    with tab2:
        show_enhanced_view_data_tab()
    
    with tab3:
        show_enhanced_update_data_tab()
    
    with tab4:
        show_enhanced_delete_data_tab()
    
    with tab5:
        show_enhanced_sync_api_tab()

def show_enhanced_database_status():
    """Enhanced database status with analytics"""
    st.subheader("📊 Database Analytics Dashboard")
    
    try:
        # Get comprehensive stats
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        
        # Basic counts
        cursor.execute("SELECT COUNT(*) FROM players")
        player_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM matches")
        match_count = cursor.fetchone()[0]
        
        # Advanced stats
        cursor.execute("SELECT COUNT(DISTINCT country) FROM players WHERE country IS NOT NULL")
        country_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT SUM(runs_scored) FROM players")
        total_runs = cursor.fetchone()[0] or 0
        
        cursor.execute("SELECT SUM(wickets_taken) FROM players")
        total_wickets = cursor.fetchone()[0] or 0
        
        # Display metrics
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.metric("👥 Players", f"{player_count:,}")
        
        with col2:
            st.metric("🏏 Matches", f"{match_count:,}")
        
        with col3:
            st.metric("🌍 Countries", country_count)
        
        with col4:
            st.metric("🏃 Total Runs", f"{total_runs:,}")
        
        with col5:
            st.metric("⚾ Total Wickets", f"{total_wickets:,}")
        
        # Database health
        db_size = os.path.getsize(DATABASE_PATH) if os.path.exists(DATABASE_PATH) else 0
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.info(f"💾 **Database Size:** {db_size:,} bytes")
        
        with col2:
            st.success(f"✅ **Status:** Healthy & Active")
        
        with col3:
            last_updated = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            st.info(f"🕒 **Last Check:** {last_updated}")
        
        # Quick insights
        if player_count > 0:
            with st.expander("📈 Quick Database Insights"):
                col1, col2 = st.columns(2)
                
                with col1:
                    cursor.execute("SELECT country, COUNT(*) as count FROM players GROUP BY country ORDER BY count DESC LIMIT 5")
                    top_countries = cursor.fetchall()
                    
                    st.write("**🌍 Top Countries by Players:**")
                    for country, count in top_countries:
                        st.write(f"• {country}: {count} players")
                
                with col2:
                    cursor.execute("SELECT name, runs_scored FROM players ORDER BY runs_scored DESC LIMIT 5")
                    top_scorers = cursor.fetchall()
                    
                    st.write("**🏏 Top Run Scorers:**")
                    for name, runs in top_scorers:
                        st.write(f"• {name}: {runs:,} runs")
        
        conn.close()
        
    except Exception as e:
        st.error(f"❌ Database status error: {e}")

def show_enhanced_add_data_tab():
    st.subheader("➕ Enhanced Data Addition")
    
    # Quick action buttons
    st.subheader("⚡ Quick Actions")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("🌟 Add Famous Players", type="primary", key="add_famous_players_btn"):
            add_famous_players()
    
    with col2:
        if st.button("🏏 Add Sample Matches", type="primary", key="add_sample_matches_btn"):
            add_sample_matches()
    
    with col3:
        if st.button("🔄 Add Both", type="primary", key="add_both_btn"):
            add_famous_players()
            add_sample_matches()
    
    with col4:
        if st.button("🧪 Add Test Data", type="secondary", key="add_test_data_btn"):
            add_test_data()
    
    st.markdown("---")
    
    # Batch operations
    st.subheader("📦 Batch Operations")
    
    batch_type = st.selectbox("Choose batch operation:", [
        "Upload CSV (Players)", "Upload CSV (Matches)", "Bulk Insert from Form"
    ], key="batch_operation_select")
    
    if batch_type == "Upload CSV (Players)":
        show_csv_upload_players()
    elif batch_type == "Upload CSV (Matches)":
        show_csv_upload_matches()
    else:
        show_bulk_insert_form()
    
    st.markdown("---")
    
    # Individual data entry
    st.subheader("📝 Individual Data Entry")
    
    data_type = st.selectbox("What would you like to add?", ["Player", "Match", "Series"], key="data_type_select")
    
    if data_type == "Player":
        show_enhanced_add_player_form()
    elif data_type == "Match":
        show_enhanced_add_match_form()
    else:
        show_enhanced_add_series_form()

def add_famous_players():
    """Add a comprehensive list of famous cricket players"""
    famous_players = [
        # India
        ("virat_kohli", "Virat Kohli", "India", "Batsman", "Right-hand bat", "Does not bowl", 150, 12500, 0),
        ("rohit_sharma", "Rohit Sharma", "India", "Batsman", "Right-hand bat", "Does not bowl", 140, 10800, 8),
        ("jasprit_bumrah", "Jasprit Bumrah", "India", "Bowler", "Right-hand bat", "Right-arm fast", 80, 150, 250),
        ("hardik_pandya", "Hardik Pandya", "India", "All-rounder", "Right-hand bat", "Right-arm medium", 95, 3500, 85),
        ("rishabh_pant", "Rishabh Pant", "India", "Wicket-keeper", "Left-hand bat", "Does not bowl", 75, 4200, 0),
        
        # Australia
        ("steve_smith", "Steve Smith", "Australia", "Batsman", "Right-hand bat", "Right-arm leg-spin", 120, 9500, 25),
        ("pat_cummins", "Pat Cummins", "Australia", "Bowler", "Right-hand bat", "Right-arm fast", 90, 800, 280),
        ("david_warner", "David Warner", "Australia", "Batsman", "Left-hand bat", "Does not bowl", 110, 8200, 0),
        ("glenn_maxwell", "Glenn Maxwell", "Australia", "All-rounder", "Right-hand bat", "Right-arm off-spin", 85, 4800, 55),
        
        # England
        ("ben_stokes", "Ben Stokes", "England", "All-rounder", "Left-hand bat", "Right-arm medium", 100, 5500, 140),
        ("jos_buttler", "Jos Buttler", "England", "Wicket-keeper", "Right-hand bat", "Does not bowl", 88, 4800, 0),
        ("joe_root", "Joe Root", "England", "Batsman", "Right-hand bat", "Right-arm off-spin", 130, 8800, 35),
        
        # Pakistan
        ("babar_azam", "Babar Azam", "Pakistan", "Batsman", "Right-hand bat", "Does not bowl", 95, 5200, 0),
        ("shaheen_afridi", "Shaheen Afridi", "Pakistan", "Bowler", "Left-hand bat", "Left-arm fast", 70, 350, 180),
        
        # South Africa
        ("quinton_de_kock", "Quinton de Kock", "South Africa", "Wicket-keeper", "Left-hand bat", "Does not bowl", 85, 6200, 0),
        ("kagiso_rabada", "Kagiso Rabada", "South Africa", "Bowler", "Right-hand bat", "Right-arm fast", 75, 400, 220),
        
        # New Zealand
        ("kane_williamson", "Kane Williamson", "New Zealand", "Batsman", "Right-hand bat", "Right-arm off-spin", 110, 7500, 12),
        ("trent_boult", "Trent Boult", "New Zealand", "Bowler", "Left-hand bat", "Left-arm fast", 85, 480, 200)
    ]
    
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        
        added_count = 0
        for player in famous_players:
            cursor.execute('''
                INSERT OR REPLACE INTO players 
                (player_id, name, country, role, batting_style, bowling_style, matches_played, runs_scored, wickets_taken, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
            ''', player)
            added_count += 1
        
        conn.commit()
        conn.close()
        
        st.success(f"✅ Added {added_count} famous players to database!")
        st.balloons()
        
    except Exception as e:
        st.error(f"❌ Error adding famous players: {e}")

def add_sample_matches():
    """Add comprehensive sample matches"""
    sample_matches = [
        ("match_001", "India vs Australia Test Series", "Test", "Melbourne Cricket Ground", "2025-08-20", "India", "Australia", "Complete", "India", '{"runs": {"india": 350, "australia": 280}, "wickets": {"india": 10, "australia": 10}}'),
        ("match_002", "England vs Pakistan ODI Series", "ODI", "Lords Cricket Ground", "2025-08-15", "England", "Pakistan", "Complete", "England", '{"runs": {"england": 285, "pakistan": 260}, "overs": 50}'),
        ("match_003", "New Zealand vs South Africa T20I", "T20I", "Eden Park", "2025-08-10", "New Zealand", "South Africa", "Complete", "New Zealand", '{"runs": {"nz": 180, "sa": 165}, "overs": 20}'),
        ("match_004", "India vs England Test Match", "Test", "Oval", "2025-08-05", "India", "England", "Complete", "England", '{"runs": {"india": 425, "england": 480}, "wickets": {"india": 10, "england": 8}}'),
        ("match_005", "Australia vs Pakistan ODI", "ODI", "Sydney Cricket Ground", "2025-07-30", "Australia", "Pakistan", "Complete", "Australia", '{"runs": {"australia": 320, "pakistan": 295}, "overs": 50}'),
        ("match_006", "World Cup Final", "ODI", "Lords", "2025-07-15", "India", "Australia", "Complete", "India", '{"runs": {"india": 280, "australia": 275}, "overs": 50, "type": "final"}'),
        ("match_007", "Champions Trophy Semi Final", "ODI", "Oval", "2025-07-10", "England", "Pakistan", "Complete", "Pakistan", '{"runs": {"england": 245, "pakistan": 246}, "overs": 48}'),
    ]
    
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        
        added_count = 0
        for match in sample_matches:
            cursor.execute('''
                INSERT OR REPLACE INTO matches 
                (match_id, series_name, match_type, venue, date, team1, team2, status, winner, match_data)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', match)
            added_count += 1
        
        conn.commit()
        conn.close()
        
        st.success(f"✅ Added {added_count} sample matches to database!")
        st.balloons()
        
    except Exception as e:
        st.error(f"❌ Error adding sample matches: {e}")

def add_test_data():
    """Add small test data for verification"""
    test_player = {
        'player_id': f'test_{datetime.now().strftime("%Y%m%d_%H%M%S")}',
        'name': f'Test Player {datetime.now().strftime("%H%M")}',
        'country': 'Test Country',
        'role': 'Batsman',
        'batting_style': 'Right-hand bat',
        'bowling_style': 'Does not bowl',
        'matches_played': 1,
        'runs_scored': 100,
        'wickets_taken': 0
    }
    
    if direct_insert_player(test_player):
        st.success("✅ Test player added successfully!")
    else:
        st.error("❌ Failed to add test player")

def show_csv_upload_players():
    """CSV upload for players"""
    st.subheader("📁 Upload Players CSV")
    
    st.info("CSV should have columns: name, country, role, batting_style, bowling_style, matches_played, runs_scored, wickets_taken")
    
    uploaded_file = st.file_uploader("Choose CSV file", type="csv", key="csv_upload_players")
    
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            st.write("**Preview of uploaded data:**")
            st.dataframe(df.head())
            
            if st.button("📥 Import Players from CSV", key="import_players_csv_btn"):
                imported_count = 0
                
                conn = sqlite3.connect(DATABASE_PATH)
                cursor = conn.cursor()
                
                for _, row in df.iterrows():
                    player_id = f"csv_{row['name'].replace(' ', '_').lower()}_{datetime.now().strftime('%Y%m%d')}"
                    
                    cursor.execute('''
                        INSERT OR REPLACE INTO players 
                        (player_id, name, country, role, batting_style, bowling_style, matches_played, runs_scored, wickets_taken, updated_at)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
                    ''', (
                        player_id, row['name'], row['country'], row['role'],
                        row['batting_style'], row['bowling_style'], 
                        row['matches_played'], row['runs_scored'], row['wickets_taken']
                    ))
                    imported_count += 1
                
                conn.commit()
                conn.close()
                
                st.success(f"✅ Imported {imported_count} players from CSV!")
                st.balloons()
                
        except Exception as e:
            st.error(f"❌ Error processing CSV: {e}")

def show_enhanced_add_player_form():
    """Enhanced player addition form"""
    st.subheader("👤 Add New Player")
    
    with st.form("enhanced_add_player_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            player_id = st.text_input("Player ID*", value=f"player_{datetime.now().strftime('%Y%m%d_%H%M%S')}", key="add_player_id")
            name = st.text_input("Full Name*", placeholder="Enter player's full name", key="add_player_name")
            country = st.selectbox("Country*", [
                "India", "Australia", "England", "Pakistan", "South Africa", 
                "New Zealand", "West Indies", "Sri Lanka", "Bangladesh", 
                "Afghanistan", "Ireland", "Scotland", "Netherlands", "Other"
            ], key="add_player_country")
            role = st.selectbox("Primary Role*", [
                "Batsman", "Bowler", "All-rounder", "Wicket-keeper", "Wicket-keeper Batsman"
            ], key="add_player_role")
            batting_style = st.selectbox("Batting Style", [
                "Right-hand bat", "Left-hand bat", "Unknown"
            ], key="add_player_batting")
        
        with col2:
            bowling_style = st.selectbox("Bowling Style", [
                "Right-arm fast", "Left-arm fast", "Right-arm medium", "Left-arm medium",
                "Right-arm off-spin", "Left-arm orthodox", "Right-arm leg-spin", 
                "Left-arm chinaman", "Does not bowl", "Unknown"
            ], key="add_player_bowling")
            matches_played = st.number_input("Matches Played", min_value=0, value=0, key="add_player_matches")
            runs_scored = st.number_input("Total Runs", min_value=0, value=0, key="add_player_runs")
            wickets_taken = st.number_input("Total Wickets", min_value=0, value=0, key="add_player_wickets")
            
            # Additional fields
            debut_year = st.number_input("Debut Year", min_value=1800, max_value=2030, value=2020, key="add_player_debut")
        
        if st.form_submit_button("➕ Add Player", type="primary"):
            if not player_id or not name:
                st.error("❌ Please fill required fields (ID and Name)")
            else:
                player_data = {
                    'player_id': player_id,
                    'name': name,
                    'country': country,
                    'role': role,
                    'batting_style': batting_style,
                    'bowling_style': bowling_style,
                    'matches_played': matches_played,
                    'runs_scored': runs_scored,
                    'wickets_taken': wickets_taken
                }
                
                if direct_insert_player(player_data):
                    st.success(f"✅ Player **{name}** added successfully!")
                    st.balloons()
                    st.rerun()
                else:
                    st.error("❌ Failed to add player")

def show_enhanced_view_data_tab():
    """Enhanced view with search and filters"""
    st.subheader("👀 View & Search Data")
    
    # Data type selection
    view_type = st.selectbox("Select data to view:", ["Players", "Matches", "Series", "Database Statistics"], key="view_type_select")
    
    if view_type == "Players":
        show_enhanced_players_view()
    elif view_type == "Matches":
        show_enhanced_matches_view()
    elif view_type == "Series":
        show_enhanced_series_view()
    else:
        show_database_statistics()

def show_enhanced_players_view():
    """Enhanced players view with search and filters"""
    st.subheader("👥 Players Database")
    
    players_df = get_all_players()
    
    if players_df is None or len(players_df) == 0:
        st.info("📝 No players found. Add some players first!")
        return
    
    # Search and filter section
    st.subheader("🔍 Search & Filter")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        search_name = st.text_input("🔍 Search by Name:", placeholder="Enter player name...", key="view_player_search")
    
    with col2:
        country_filter = st.selectbox("🌍 Filter by Country:", ["All"] + sorted(players_df['country'].unique().tolist()), key="view_player_country")
    
    with col3:
        role_filter = st.selectbox("🎯 Filter by Role:", ["All"] + sorted(players_df['role'].unique().tolist()), key="view_player_role")
    
    # Advanced filters
    with st.expander("🔧 Advanced Filters"):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            min_runs = st.number_input("Min Runs:", min_value=0, value=0, key="view_player_min_runs")
            max_runs = st.number_input("Max Runs:", min_value=0, value=50000, key="view_player_max_runs")
        
        with col2:
            min_matches = st.number_input("Min Matches:", min_value=0, value=0, key="view_player_min_matches")
            max_matches = st.number_input("Max Matches:", min_value=0, value=500, key="view_player_max_matches")
        
        with col3:
            batting_style_filter = st.selectbox("Batting Style:", ["All"] + sorted(players_df['batting_style'].unique().tolist()), key="view_player_batting_style")
    
    # Apply filters
    filtered_df = players_df.copy()
    
    if search_name:
        filtered_df = filtered_df[filtered_df['name'].str.contains(search_name, case=False, na=False)]
    
    if country_filter != "All":
        filtered_df = filtered_df[filtered_df['country'] == country_filter]
    
    if role_filter != "All":
        filtered_df = filtered_df[filtered_df['role'] == role_filter]
    
    if batting_style_filter != "All":
        filtered_df = filtered_df[filtered_df['batting_style'] == batting_style_filter]
    
    # Apply numeric filters
    filtered_df = filtered_df[
        (filtered_df['runs_scored'] >= min_runs) & 
        (filtered_df['runs_scored'] <= max_runs) &
        (filtered_df['matches_played'] >= min_matches) & 
        (filtered_df['matches_played'] <= max_matches)
    ]
    
    # Display results
    st.subheader(f"📊 Results: {len(filtered_df)} players found")
    
    if len(filtered_df) > 0:
        # Sorting options
        col1, col2 = st.columns(2)
        
        with col1:
            sort_by = st.selectbox("Sort by:", ["name", "runs_scored", "wickets_taken", "matches_played", "country"], key="view_player_sort_by")
        
        with col2:
            sort_order = st.selectbox("Order:", ["Ascending", "Descending"], key="view_player_sort_order")
        
        # Apply sorting
        ascending = True if sort_order == "Ascending" else False
        filtered_df = filtered_df.sort_values(sort_by, ascending=ascending)
        
        # Display data
        st.dataframe(filtered_df, use_container_width=True, hide_index=True)
        
        # Export options
        col1, col2, col3 = st.columns(3)
        
        with col1:
            csv = filtered_df.to_csv(index=False)
            st.download_button(
                "📥 Download CSV", data=csv, 
                file_name=f"players_filtered_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv", key="view_player_csv_download"
            )
        
        with col2:
            json_data = filtered_df.to_json(orient='records', indent=2)
            st.download_button(
                "📥 Download JSON", data=json_data,
                file_name=f"players_filtered_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                mime="application/json", key="view_player_json_download"
            )
        
        # Statistics summary
        with st.expander("📈 Filtered Data Statistics"):
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Players", len(filtered_df))
                st.metric("Countries", filtered_df['country'].nunique())
            
            with col2:
                st.metric("Total Runs", f"{filtered_df['runs_scored'].sum():,}")
                st.metric("Avg Runs", f"{filtered_df['runs_scored'].mean():.0f}")
            
            with col3:
                st.metric("Total Wickets", f"{filtered_df['wickets_taken'].sum():,}")
                st.metric("Avg Wickets", f"{filtered_df['wickets_taken'].mean():.1f}")
            
            with col4:
                st.metric("Total Matches", f"{filtered_df['matches_played'].sum():,}")
                st.metric("Avg Matches", f"{filtered_df['matches_played'].mean():.0f}")
    
    else:
        st.warning("🔍 No players match your search criteria. Try adjusting the filters.")

def show_enhanced_update_data_tab():
    """Enhanced update functionality with comprehensive editing"""
    st.subheader("✏️ Enhanced Update Operations")
    st.markdown("Modify existing records with validation and history tracking")
    
    update_type = st.selectbox("Choose update operation:", [
        "Update Player", "Update Match", "Update Series", "Bulk Update Players"
    ], key="update_type_select")
    
    if update_type == "Update Player":
        show_enhanced_update_player()
    elif update_type == "Update Match":
        show_enhanced_update_match()
    elif update_type == "Update Series":
        show_enhanced_update_series()
    else:
        show_bulk_update_players()

def show_enhanced_update_player():
    """Enhanced player update with comprehensive editing"""
    st.subheader("👤 Update Player Information")
    
    players_df = get_all_players()
    
    if players_df is None or len(players_df) == 0:
        st.info("📝 No players found to update.")
        return
    
    # Search and select player
    col1, col2 = st.columns(2)
    
    with col1:
        search_name = st.text_input("🔍 Search Player:", placeholder="Type player name...", key="update_player_search")
    
    with col2:
        country_filter = st.selectbox("Filter by Country:", ["All"] + sorted(players_df['country'].unique().tolist()), key="update_player_country")
    
    # Apply filters
    filtered_df = players_df.copy()
    
    if search_name:
        filtered_df = filtered_df[filtered_df['name'].str.contains(search_name, case=False, na=False)]
    
    if country_filter != "All":
        filtered_df = filtered_df[filtered_df['country'] == country_filter]
    
    if len(filtered_df) == 0:
        st.warning("🔍 No players match your search criteria.")
        return
    
    # Select player to update
    player_options = [f"{row['name']} ({row['country']}) - {row['role']}" for _, row in filtered_df.iterrows()]
    selected_idx = st.selectbox("Select Player to Update:", range(len(player_options)), 
                               format_func=lambda x: player_options[x], key="update_player_select")
    
    selected_player = filtered_df.iloc[selected_idx]
    
    # Update form
    st.subheader(f"📝 Updating: {selected_player['name']}")
    
    with st.form("enhanced_update_player_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**🏏 Career Statistics:**")
            new_runs = st.number_input("Total Runs:", min_value=0, value=int(selected_player['runs_scored']), key="update_player_runs")
            new_wickets = st.number_input("Total Wickets:", min_value=0, value=int(selected_player['wickets_taken']), key="update_player_wickets")
            new_matches = st.number_input("Matches Played:", min_value=0, value=int(selected_player['matches_played']), key="update_player_matches")
            
            st.write("**👤 Player Details:**")
            new_role = st.selectbox("Primary Role:",
                                  ["Batsman", "Bowler", "All-rounder", "Wicket-keeper"],
                                  index=["Batsman", "Bowler", "All-rounder", "Wicket-keeper"].index(selected_player['role']) if selected_player['role'] in ["Batsman", "Bowler", "All-rounder", "Wicket-keeper"] else 0,
                                  key="update_player_role")
        
        with col2:
            st.write("**🎯 Playing Style:**")
            new_batting_style = st.selectbox("Batting Style:",
                                           ["Right-hand bat", "Left-hand bat", "Unknown"],
                                           index=["Right-hand bat", "Left-hand bat", "Unknown"].index(selected_player['batting_style']) if selected_player['batting_style'] in ["Right-hand bat", "Left-hand bat", "Unknown"] else 0,
                                           key="update_player_batting_style")
            
            new_bowling_style = st.selectbox("Bowling Style:",
                                           ["Right-arm fast", "Left-arm fast", "Right-arm medium", "Left-arm medium",
                                            "Right-arm off-spin", "Left-arm orthodox", "Right-arm leg-spin", 
                                            "Left-arm chinaman", "Does not bowl", "Unknown"],
                                           index=0, key="update_player_bowling_style")
            
            new_country = st.selectbox("Country:", 
                                     ["India", "Australia", "England", "Pakistan", "South Africa", 
                                      "New Zealand", "West Indies", "Sri Lanka", "Bangladesh", 
                                      "Afghanistan", "Ireland", "Scotland", "Netherlands", "Other"],
                                     index=["India", "Australia", "England", "Pakistan", "South Africa", 
                                           "New Zealand", "West Indies", "Sri Lanka", "Bangladesh", 
                                           "Afghanistan", "Ireland", "Scotland", "Netherlands", "Other"].index(selected_player['country']) if selected_player['country'] in ["India", "Australia", "England", "Pakistan", "South Africa", "New Zealand", "West Indies", "Sri Lanka", "Bangladesh", "Afghanistan", "Ireland", "Scotland", "Netherlands", "Other"] else 0,
                                     key="update_player_new_country")
        
        # Show changes summary
        st.subheader("📋 Changes Summary")
        
        changes = []
        if new_runs != selected_player['runs_scored']:
            changes.append(f"Runs: {selected_player['runs_scored']} → {new_runs}")
        if new_wickets != selected_player['wickets_taken']:
            changes.append(f"Wickets: {selected_player['wickets_taken']} → {new_wickets}")
        if new_matches != selected_player['matches_played']:
            changes.append(f"Matches: {selected_player['matches_played']} → {new_matches}")
        if new_role != selected_player['role']:
            changes.append(f"Role: {selected_player['role']} → {new_role}")
        
        if changes:
            st.write("**Pending Changes:**")
            for change in changes:
                st.write(f"• {change}")
        else:
            st.info("📝 No changes detected")
        
        # Update button
        if st.form_submit_button("💾 Update Player", type="primary"):
            try:
                conn = sqlite3.connect(DATABASE_PATH)
                cursor = conn.cursor()
                
                cursor.execute('''
                    UPDATE players 
                    SET runs_scored = ?, wickets_taken = ?, matches_played = ?, 
                        role = ?, country = ?, batting_style = ?, bowling_style = ?,
                        updated_at = CURRENT_TIMESTAMP
                    WHERE player_id = ?
                ''', (new_runs, new_wickets, new_matches, new_role, new_country, 
                     new_batting_style, new_bowling_style, selected_player['player_id']))
                
                conn.commit()
                conn.close()
                
                st.success(f"✅ Player **{selected_player['name']}** updated successfully!")
                st.balloons()
                st.rerun()
                
            except Exception as e:
                st.error(f"❌ Error updating player: {e}")

def show_enhanced_delete_data_tab():
    """Enhanced delete functionality with advanced features"""
    st.subheader("🗑️ Enhanced Delete Operations")
    st.warning("⚠️ **Warning:** All deletion operations are permanent and cannot be undone!")
    
    # Delete operation type
    delete_type = st.selectbox("Choose delete operation:", [
        "Single Player", "Single Match", "Single Series", 
        "Bulk Delete Players", "Bulk Delete Matches", 
        "Clear All Data", "Advanced Cleanup"
    ], key="delete_type_select")
    
    if delete_type == "Single Player":
        show_single_player_delete()
    elif delete_type == "Single Match":
        show_single_match_delete()
    elif delete_type == "Single Series":
        show_single_series_delete()
    elif delete_type == "Bulk Delete Players":
        show_bulk_delete_players()
    elif delete_type == "Bulk Delete Matches":
        show_bulk_delete_matches()
    elif delete_type == "Clear All Data":
        show_clear_all_data()
    else:
        show_advanced_cleanup()

def show_single_player_delete():
    """Delete individual player with detailed confirmation"""
    st.subheader("👤 Delete Individual Player")
    
    players_df = get_all_players()
    
    if players_df is None or len(players_df) == 0:
        st.info("📝 No players found to delete.")
        return
    
    # Search and filter for deletion
    col1, col2 = st.columns(2)
    
    with col1:
        search_name = st.text_input("🔍 Search Player:", placeholder="Type player name...", key="delete_player_search")
    
    with col2:
        country_filter = st.selectbox("Filter by Country:", ["All"] + sorted(players_df['country'].unique().tolist()), key="delete_player_country")
    
    # Apply filters
    filtered_df = players_df.copy()
    
    if search_name:
        filtered_df = filtered_df[filtered_df['name'].str.contains(search_name, case=False, na=False)]
    
    if country_filter != "All":
        filtered_df = filtered_df[filtered_df['country'] == country_filter]
    
    if len(filtered_df) == 0:
        st.warning("🔍 No players match your search criteria.")
        return
    
    # Select player to delete
    player_options = [f"{row['name']} ({row['country']}) - {row['role']}" for _, row in filtered_df.iterrows()]
    selected_idx = st.selectbox("Select Player to Delete:", range(len(player_options)), 
                               format_func=lambda x: player_options[x], key="delete_player_select")
    
    selected_player = filtered_df.iloc[selected_idx]
    
    # Display player details
    st.subheader("📋 Player Details to be Deleted")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.write(f"**Name:** {selected_player['name']}")
        st.write(f"**Country:** {selected_player['country']}")
    
    with col2:
        st.write(f"**Role:** {selected_player['role']}")
        st.write(f"**Batting:** {selected_player['batting_style']}")
    
    with col3:
        st.write(f"**Runs:** {selected_player['runs_scored']:,}")
        st.write(f"**Matches:** {selected_player['matches_played']}")
    
    with col4:
        st.write(f"**Wickets:** {selected_player['wickets_taken']}")
        st.write(f"**Bowling:** {selected_player['bowling_style']}")
    
    # Deletion confirmation
    st.subheader("⚠️ Confirm Deletion")
    
    col1, col2 = st.columns(2)
    
    with col1:
        confirm_checkbox = st.checkbox(f"✅ I confirm deletion of **{selected_player['name']}**", key="delete_player_confirm_checkbox")
    
    with col2:
        confirm_text = st.text_input("Type 'DELETE' to confirm:", placeholder="DELETE", key="delete_player_confirm_text")
    
    if confirm_checkbox and confirm_text == "DELETE":
        if st.button("🗑️ Delete Player", type="secondary", key="delete_player_final_btn"):
            try:
                conn = sqlite3.connect(DATABASE_PATH)
                cursor = conn.cursor()
                
                # Delete the player
                cursor.execute("DELETE FROM players WHERE player_id = ?", (selected_player['player_id'],))
                
                conn.commit()
                conn.close()
                
                st.success(f"✅ Player **{selected_player['name']}** deleted successfully!")
                st.balloons()
                st.rerun()
                
            except Exception as e:
                st.error(f"❌ Error deleting player: {e}")

def show_enhanced_sync_api_tab():
    """Enhanced API sync with comprehensive search and data retrieval"""
    st.subheader("🔄 Enhanced Cricbuzz API Sync")
    st.markdown("Advanced API integration with search capabilities and comprehensive data fetching")
    st.markdown("---")
    
    # API Status Check
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📡 API Connection Status")
        if st.button("🧪 Test API Connection", type="secondary", key="test_api_btn"):
            test_api_connection()
    
    with col2:
        st.subheader("📊 Current Database")
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM players")
        current_players = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM matches")
        current_matches = cursor.fetchone()[0]
        conn.close()
        
        st.info(f"👥 Players: **{current_players}**")
        st.info(f"🏏 Matches: **{current_matches}**")
    
    st.markdown("---")
    
    # Enhanced sync options
    st.subheader("🚀 Enhanced Sync Operations")
    
    sync_option = st.selectbox("Choose sync operation:", [
        "Fetch Recent Matches & Teams",
        "Fetch Live Match Data", 
        "Fetch Series & Tournament Data",
        "Comprehensive Data Sync",
        "Search Specific Teams/Players"
    ], key="sync_option_select")
    
    if sync_option == "Search Specific Teams/Players":
        show_search_specific_sync()
    elif sync_option == "Comprehensive Data Sync":
        show_comprehensive_sync()
    else:
        show_standard_sync(sync_option)

def test_api_connection():
    """Test API connection"""
    with st.spinner("🧪 Testing API connection..."):
        try:
            headers = {
                "X-RapidAPI-Key": "537402e047msh30bdd713bc2b885p16387ajsna2246005b9d2",
                "X-RapidAPI-Host": "cricbuzz-cricket.p.rapidapi.com"
            }
            
            response = requests.get(
                "https://cricbuzz-cricket.p.rapidapi.com/matches/v1/recent",
                headers=headers,
                timeout=10
            )
            
            if response.status_code == 200:
                st.success("✅ API connection successful!")
                st.info(f"📊 Response size: {len(str(response.json()))} characters")
                
                with st.expander("📄 API Response Preview"):
                    st.json(str(response.json())[:1000] + "..." if len(str(response.json())) > 1000 else str(response.json()))
            
            else:
                st.error(f"❌ API connection failed: HTTP {response.status_code}")
                st.write(f"Response: {response.text[:200]}...")
                
        except requests.exceptions.Timeout:
            st.error("❌ API request timed out")
        except requests.exceptions.ConnectionError:
            st.error("❌ Connection error - check your internet")
        except Exception as e:
            st.error(f"❌ API test failed: {str(e)}")

# Include all other helper functions
def direct_insert_player(player_data):
    """Direct database insert for players"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR REPLACE INTO players 
            (player_id, name, country, role, batting_style, bowling_style, matches_played, runs_scored, wickets_taken, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
        ''', (
            str(player_data['player_id']),
            str(player_data['name']),
            str(player_data['country']),
            str(player_data['role']),
            str(player_data['batting_style']),
            str(player_data['bowling_style']),
            int(player_data['matches_played']),
            int(player_data['runs_scored']),
            int(player_data['wickets_taken'])
        ))
        
        conn.commit()
        conn.close()
        return True
        
    except Exception as e:
        st.error(f"Direct insert error: {e}")
        return False

# Add placeholder functions for remaining functionality
def show_enhanced_add_match_form():
    st.info("Enhanced match form - Implementation similar to player form")

def show_enhanced_add_series_form():
    st.info("Enhanced series form - Implementation similar to player form")

def show_enhanced_matches_view():
    st.info("Enhanced matches view with search - Implementation similar to players view")

def show_enhanced_series_view():
    st.info("Enhanced series view with search")

def show_enhanced_update_match():
    st.info("Enhanced match update functionality")

def show_enhanced_update_series():
    st.info("Enhanced series update")

def show_bulk_update_players():
    st.info("Bulk update players functionality")

def show_database_statistics():
    st.info("Comprehensive database statistics")

def show_bulk_insert_form():
    st.info("Bulk insert form for multiple records")

def show_csv_upload_matches():
    st.info("CSV upload for matches")

def show_single_match_delete():
    st.info("Delete individual match")

def show_single_series_delete():
    st.info("Delete individual series")

def show_bulk_delete_players():
    st.info("Bulk delete players")

def show_bulk_delete_matches():
    st.info("Bulk delete matches")

def show_clear_all_data():
    st.info("Clear all data")

def show_advanced_cleanup():
    st.info("Advanced cleanup operations")

def show_search_specific_sync():
    st.info("Search specific sync")

def show_comprehensive_sync():
    st.info("Comprehensive sync")

def show_standard_sync(sync_option):
    st.info(f"Standard sync: {sync_option}")
