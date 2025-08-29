import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.db_connection import execute_query, get_all_players
from utils.cricbuzz_api import api

def show_top_stats():
    st.title("📊 Cricket Statistics & Analytics")
    st.markdown("Comprehensive player and match statistics")
    st.markdown("---")
    
    # Sidebar filters
    st.sidebar.header("🔧 Filters")
    
    stat_type = st.sidebar.selectbox(
        "Select Statistics Type",
        ["Player Performance", "Batting Statistics", "Bowling Statistics", "Team Comparisons"]
    )
    
    # Main content based on selection
    if stat_type == "Player Performance":
        show_player_performance()
    elif stat_type == "Batting Statistics":
        show_batting_stats()
    elif stat_type == "Bowling Statistics":
        show_bowling_stats()
    elif stat_type == "Team Comparisons":
        show_team_comparisons()

def show_player_performance():
    st.subheader("🏏 Player Performance Overview")
    
    # Get players data
    players_df = get_all_players()
    
    if players_df is not None and len(players_df) > 0:
        # Top performers metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            top_run_scorer = players_df.loc[players_df['runs_scored'].idxmax()]
            st.metric(
                "🏆 Top Run Scorer",
                top_run_scorer['name'],
                f"{top_run_scorer['runs_scored']} runs"
            )
        
        with col2:
            top_wicket_taker = players_df.loc[players_df['wickets_taken'].idxmax()]
            st.metric(
                "🎯 Top Wicket Taker",
                top_wicket_taker['name'],
                f"{top_wicket_taker['wickets_taken']} wickets"
            )
        
        with col3:
            most_experienced = players_df.loc[players_df['matches_played'].idxmax()]
            st.metric(
                "👨‍🦳 Most Experienced",
                most_experienced['name'],
                f"{most_experienced['matches_played']} matches"
            )
        
        with col4:
            total_players = len(players_df)
            st.metric(
                "👥 Total Players",
                total_players,
                "in database"
            )
        
        # Player search and details
        st.markdown("---")
        st.subheader("🔍 Player Search & Details")
        
        # Search functionality
        search_term = st.text_input("Search for a player:", placeholder="Enter player name...")
        
        if search_term:
            filtered_players = players_df[
                players_df['name'].str.contains(search_term, case=False, na=False)
            ]
            
            if len(filtered_players) > 0:
                selected_player = st.selectbox(
                    "Select Player:",
                    filtered_players['name'].tolist()
                )
                
                player_data = filtered_players[filtered_players['name'] == selected_player].iloc[0]
                display_player_details(player_data)
            else:
                st.info("No players found matching your search.")
        
        # Top players table
        st.markdown("---")
        st.subheader("📋 Top Players by Performance")
        
        # Create tabs for different rankings
        tab1, tab2, tab3 = st.tabs(["🏏 Top Batsmen", "⚾ Top Bowlers", "🏅 Most Active"])
        
        with tab1:
            top_batsmen = players_df.nlargest(10, 'runs_scored')[
                ['name', 'country', 'runs_scored', 'matches_played']
            ]
            top_batsmen['Average'] = (top_batsmen['runs_scored'] / 
                                    top_batsmen['matches_played'].replace(0, 1)).round(2)
            st.dataframe(top_batsmen, use_container_width=True)
        
        with tab2:
            top_bowlers = players_df.nlargest(10, 'wickets_taken')[
                ['name', 'country', 'wickets_taken', 'matches_played']
            ]
            top_bowlers['Wickets per Match'] = (top_bowlers['wickets_taken'] / 
                                              top_bowlers['matches_played'].replace(0, 1)).round(2)
            st.dataframe(top_bowlers, use_container_width=True)
        
        with tab3:
            most_active = players_df.nlargest(10, 'matches_played')[
                ['name', 'country', 'matches_played', 'runs_scored', 'wickets_taken']
            ]
            st.dataframe(most_active, use_container_width=True)
        
    else:
        st.info("📝 No player data available. Please add some players using the CRUD operations page.")

def display_player_details(player_data):
    """Display detailed player information."""
    st.subheader(f"👤 {player_data['name']} - Player Profile")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.write(f"**Country:** {player_data['country']}")
        st.write(f"**Role:** {player_data['role']}")
        st.write(f"**Matches Played:** {player_data['matches_played']}")
    
    with col2:
        st.write(f"**Batting Style:** {player_data['batting_style']}")
        st.write(f"**Bowling Style:** {player_data['bowling_style']}")
        st.write(f"**Runs Scored:** {player_data['runs_scored']}")
    
    with col3:
        st.write(f"**Wickets Taken:** {player_data['wickets_taken']}")
        if player_data['matches_played'] > 0:
            avg_runs = player_data['runs_scored'] / player_data['matches_played']
            st.write(f"**Average Runs:** {avg_runs:.2f}")
            avg_wickets = player_data['wickets_taken'] / player_data['matches_played']
            st.write(f"**Wickets per Match:** {avg_wickets:.2f}")

def show_batting_stats():
    st.subheader("🏏 Batting Statistics Analysis")
    
    # Custom SQL queries for batting analysis
    batting_queries = {
        "Top Run Scorers": """
            SELECT name, country, runs_scored, matches_played,
                   ROUND(CAST(runs_scored AS FLOAT) / NULLIF(matches_played, 0), 2) as average
            FROM players 
            WHERE runs_scored > 0
            ORDER BY runs_scored DESC 
            LIMIT 20
        """,
        
        "Country-wise Batting Performance": """
            SELECT country, 
                   COUNT(*) as players,
                   SUM(runs_scored) as total_runs,
                   ROUND(AVG(CAST(runs_scored AS FLOAT) / NULLIF(matches_played, 0)), 2) as avg_average
            FROM players 
            WHERE country IS NOT NULL AND runs_scored > 0
            GROUP BY country 
            ORDER BY total_runs DESC
        """,
        
        "Batting Style Analysis": """
            SELECT batting_style,
                   COUNT(*) as players,
                   AVG(runs_scored) as avg_runs,
                   AVG(CAST(runs_scored AS FLOAT) / NULLIF(matches_played, 0)) as avg_average
            FROM players 
            WHERE batting_style IS NOT NULL AND runs_scored > 0
            GROUP BY batting_style
            ORDER BY avg_runs DESC
        """
    }
    
    selected_query = st.selectbox("Select Batting Analysis:", list(batting_queries.keys()))
    
    df = execute_query(batting_queries[selected_query])
    
    if df is not None and len(df) > 0:
        st.dataframe(df, use_container_width=True)
        
        # Create visualizations
        if selected_query == "Country-wise Batting Performance":
            fig = px.bar(df, x='country', y='total_runs', 
                        title='Total Runs by Country',
                        labels={'total_runs': 'Total Runs', 'country': 'Country'})
            st.plotly_chart(fig, use_container_width=True)
        
        elif selected_query == "Batting Style Analysis":
            fig = px.pie(df, values='players', names='batting_style',
                        title='Distribution of Players by Batting Style')
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No batting data available for analysis.")

def show_bowling_stats():
    st.subheader("⚾ Bowling Statistics Analysis")
    
    bowling_queries = {
        "Top Wicket Takers": """
            SELECT name, country, wickets_taken, matches_played,
                   ROUND(CAST(wickets_taken AS FLOAT) / NULLIF(matches_played, 0), 2) as wickets_per_match
            FROM players 
            WHERE wickets_taken > 0
            ORDER BY wickets_taken DESC 
            LIMIT 20
        """,
        
        "Country-wise Bowling Performance": """
            SELECT country, 
                   COUNT(*) as bowlers,
                   SUM(wickets_taken) as total_wickets,
                   ROUND(AVG(CAST(wickets_taken AS FLOAT) / NULLIF(matches_played, 0)), 2) as avg_wickets_per_match
            FROM players 
            WHERE country IS NOT NULL AND wickets_taken > 0
            GROUP BY country 
            ORDER BY total_wickets DESC
        """,
        
        "Bowling Style Analysis": """
            SELECT bowling_style,
                   COUNT(*) as bowlers,
                   AVG(wickets_taken) as avg_wickets,
                   AVG(CAST(wickets_taken AS FLOAT) / NULLIF(matches_played, 0)) as avg_wickets_per_match
            FROM players 
            WHERE bowling_style IS NOT NULL AND wickets_taken > 0
            GROUP BY bowling_style
            ORDER BY avg_wickets DESC
        """
    }
    
    selected_query = st.selectbox("Select Bowling Analysis:", list(bowling_queries.keys()))
    
    df = execute_query(bowling_queries[selected_query])
    
    if df is not None and len(df) > 0:
        st.dataframe(df, use_container_width=True)
        
        # Create visualizations
        if selected_query == "Country-wise Bowling Performance":
            fig = px.bar(df, x='country', y='total_wickets', 
                        title='Total Wickets by Country',
                        labels={'total_wickets': 'Total Wickets', 'country': 'Country'})
            st.plotly_chart(fig, use_container_width=True)
        
        elif selected_query == "Bowling Style Analysis":
            fig = px.bar(df, x='bowling_style', y='avg_wickets',
                        title='Average Wickets by Bowling Style',
                        labels={'avg_wickets': 'Average Wickets', 'bowling_style': 'Bowling Style'})
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No bowling data available for analysis.")

def show_team_comparisons():
    st.subheader("🏆 Team & Country Comparisons")
    
    team_queries = {
        "Overall Country Performance": """
            SELECT country,
                   COUNT(*) as total_players,
                   SUM(runs_scored) as total_runs,
                   SUM(wickets_taken) as total_wickets,
                   AVG(matches_played) as avg_matches_per_player
            FROM players 
            WHERE country IS NOT NULL
            GROUP BY country
            ORDER BY total_players DESC
        """,
        
        "All-rounders by Country": """
            SELECT country,
                COUNT(*) as all_rounders,
                AVG(runs_scored) as avg_runs,
                AVG(wickets_taken) as avg_wickets
            FROM players 
            WHERE country IS NOT NULL AND runs_scored > 100 AND wickets_taken > 10
            GROUP BY country
            ORDER BY all_rounders DESC
        """,
        
        "Player Role Distribution": """
            SELECT role,
                   COUNT(*) as players,
                   AVG(runs_scored) as avg_runs,
                   AVG(wickets_taken) as avg_wickets
            FROM players 
            WHERE role IS NOT NULL
            GROUP BY role
            ORDER BY players DESC
        """
    }
    
    selected_query = st.selectbox("Select Team Analysis:", list(team_queries.keys()))
    
    df = execute_query(team_queries[selected_query])
    
    if df is not None and len(df) > 0:
        st.dataframe(df, use_container_width=True)
        
        # Create visualizations based on query type
        if "Country" in selected_query:
            if len(df.columns) > 2:
                # Multi-metric comparison
                fig = go.Figure()
                
                for column in df.columns[1:]:  # Skip country column
                    if df[column].dtype in ['int64', 'float64']:
                        fig.add_trace(go.Bar(
                            name=column.replace('_', ' ').title(),
                            x=df['country'] if 'country' in df.columns else df.iloc[:, 0],
                            y=df[column]
                        ))
                
                fig.update_layout(
                    title=f'{selected_query} - Multi-Metric Comparison',
                    xaxis_title='Country',
                    yaxis_title='Values',
                    barmode='group'
                )
                
                st.plotly_chart(fig, use_container_width=True)
        
        elif selected_query == "Player Role Distribution":
            col1, col2 = st.columns(2)
            
            with col1:
                fig_pie = px.pie(df, values='players', names='role',
                            title='Distribution of Players by Role')
                st.plotly_chart(fig_pie, use_container_width=True)
            
            with col2:
                fig_bar = px.bar(df, x='role', y='avg_runs',title='Average Runs by Player Role',
                            labels={'avg_runs': 'Average Runs', 'role': 'Player Role'})
                st.plotly_chart(fig_bar, use_container_width=True)
    
    else:
        st.info("No team comparison data available.")
