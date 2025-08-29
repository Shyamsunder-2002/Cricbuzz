import streamlit as st
import pandas as pd
import plotly.express as px
from utils.db_connection import execute_query, get_db_connection
import sqlite3

def show_sql_queries():
    st.title("🔍 Custom SQL Query Interface")
    st.markdown("Execute custom SQL queries on the cricket database")
    st.markdown("---")
    
    # Database schema information
    with st.expander("📋 Database Schema Reference", expanded=False):
        show_database_schema()
    
    # Pre-defined query templates
    st.subheader("📝 Query Templates")
    
    templates = {
        "All Players": "SELECT * FROM players ORDER BY name;",
        
        "Top Run Scorers": """
            SELECT name, country, runs_scored, matches_played,
                   ROUND(CAST(runs_scored AS FLOAT) / NULLIF(matches_played, 0), 2) as average
            FROM players 
            WHERE runs_scored > 0
            ORDER BY runs_scored DESC 
            LIMIT 10;
        """,
        
        "Top Wicket Takers": """
            SELECT name, country, wickets_taken, matches_played,
                   ROUND(CAST(wickets_taken AS FLOAT) / NULLIF(matches_played, 0), 2) as wickets_per_match
            FROM players 
            WHERE wickets_taken > 0
            ORDER BY wickets_taken DESC 
            LIMIT 10;
        """,
        
        "Country Statistics": """
            SELECT country, 
                   COUNT(*) as total_players,
                   SUM(runs_scored) as total_runs,
                   SUM(wickets_taken) as total_wickets,
                   ROUND(AVG(matches_played), 2) as avg_matches
            FROM players 
            WHERE country IS NOT NULL
            GROUP BY country 
            ORDER BY total_players DESC;
        """,
        
        "All-Rounders": """
            SELECT name, country, runs_scored, wickets_taken, matches_played,
                   ROUND(CAST(runs_scored AS FLOAT) / NULLIF(matches_played, 0), 2) as batting_avg,
                   ROUND(CAST(wickets_taken AS FLOAT) / NULLIF(matches_played, 0), 2) as bowling_avg
            FROM players 
            WHERE runs_scored > 500 AND wickets_taken > 20
            ORDER BY (runs_scored + wickets_taken) DESC;
        """,
        
        "Recent Matches": """
            SELECT match_id, series_name, team1, team2, venue, date, status, winner
            FROM matches 
            ORDER BY date DESC 
            LIMIT 20;
        """,
        
        "Match Statistics": """
            SELECT 
                series_name,
                COUNT(*) as total_matches,
                COUNT(CASE WHEN status = 'Complete' THEN 1 END) as completed_matches,
                COUNT(DISTINCT venue) as unique_venues
            FROM matches 
            GROUP BY series_name
            ORDER BY total_matches DESC;
        """
    }
    
    # Template selection
    col1, col2 = st.columns([2, 1])
    
    with col1:
        selected_template = st.selectbox(
            "Choose a query template:",
            ["Custom Query"] + list(templates.keys())
        )
    
    with col2:
        if st.button("🔄 Clear Query"):
            st.session_state.sql_query = ""
    
    # Query editor
    st.subheader("✏️ SQL Query Editor")
    
    if selected_template != "Custom Query":
        default_query = templates[selected_template]
    else:
        default_query = st.session_state.get('sql_query', "-- Enter your SQL query here\nSELECT * FROM players LIMIT 10;")
    
    sql_query = st.text_area(
        "SQL Query:",
        value=default_query,
        height=200,
        help="Write your SQL query here. Use the schema reference above for table and column names."
    )
    
    # Store query in session state
    st.session_state.sql_query = sql_query
    
    # Query execution buttons
    col1, col2, col3 = st.columns([1, 1, 2])
    
    with col1:
        execute_button = st.button("🚀 Execute Query", type="primary")
    
    with col2:
        explain_button = st.button("📖 Explain Query")
    
    with col3:
        export_results = st.checkbox("Export results to CSV")
    
    # Execute query
    if execute_button and sql_query.strip():
        execute_custom_query(sql_query, export_results)
    
    # Explain query
    if explain_button and sql_query.strip():
        explain_query(sql_query)
    
    # Query history
    show_query_history()

def show_database_schema():
    """Display database schema information."""
    
    schema_info = {
        "players": {
            "description": "Player information and statistics",
            "columns": {
                "id": "Primary key (INTEGER)",
                "player_id": "Unique player identifier (TEXT)",
                "name": "Player name (TEXT)",
                "country": "Player country (TEXT)",
                "role": "Player role (TEXT)",
                "batting_style": "Batting style (TEXT)",
                "bowling_style": "Bowling style (TEXT)",
                "matches_played": "Number of matches (INTEGER)",
                "runs_scored": "Total runs scored (INTEGER)",
                "wickets_taken": "Total wickets taken (INTEGER)",
                "created_at": "Record creation timestamp",
                "updated_at": "Record update timestamp"
            }
        },
        "matches": {
            "description": "Match information and results",
            "columns": {
                "id": "Primary key (INTEGER)",
                "match_id": "Unique match identifier (TEXT)",
                "series_name": "Series name (TEXT)",
                "match_type": "Match format (TEXT)",
                "venue": "Match venue (TEXT)",
                "date": "Match date (TEXT)",
                "team1": "First team name (TEXT)",
                "team2": "Second team name (TEXT)",
                "status": "Match status (TEXT)",
                "winner": "Winning team (TEXT)",
                "match_data": "Additional match data (TEXT)",
                "created_at": "Record creation timestamp"
            }
        },
        "player_stats": {
            "description": "Detailed player statistics per match",
            "columns": {
                "id": "Primary key (INTEGER)",
                "player_id": "Player identifier (TEXT)",
                "match_id": "Match identifier (TEXT)",
                "runs": "Runs scored in match (INTEGER)",
                "balls_faced": "Balls faced (INTEGER)",
                "fours": "Number of fours (INTEGER)",
                "sixes": "Number of sixes (INTEGER)",
                "wickets": "Wickets taken (INTEGER)",
                "overs_bowled": "Overs bowled (REAL)",
                "runs_conceded": "Runs conceded (INTEGER)",
                "strike_rate": "Batting strike rate (REAL)",
                "economy_rate": "Bowling economy rate (REAL)",
                "created_at": "Record creation timestamp"
            }
        },
        "series": {
            "description": "Cricket series information",
            "columns": {
                "id": "Primary key (INTEGER)",
                "series_id": "Unique series identifier (TEXT)",
                "series_name": "Series name (TEXT)",
                "series_type": "Series type (TEXT)",
                "start_date": "Series start date (TEXT)",
                "end_date": "Series end date (TEXT)",
                "teams": "Participating teams (TEXT)",
                "created_at": "Record creation timestamp"
            }
        }
    }
    
    for table_name, table_info in schema_info.items():
        st.write(f"**{table_name.upper()}** - {table_info['description']}")
        
        # Create columns dataframe for better display
        columns_data = []
        for col_name, col_desc in table_info['columns'].items():
            columns_data.append({"Column": col_name, "Description": col_desc})
        
        columns_df = pd.DataFrame(columns_data)
        st.dataframe(columns_df, use_container_width=True, hide_index=True)
        st.markdown("---")

def execute_custom_query(sql_query, export_results=False):
    """Execute custom SQL query and display results."""
    
    st.subheader("📊 Query Results")
    
    # Validate query (basic security check)
    if not validate_query(sql_query):
        st.error("❌ Query contains potentially harmful operations. Only SELECT statements are allowed.")
        return
    
    try:
        with st.spinner("Executing query..."):
            df = execute_query(sql_query)
        
        if df is not None:
            if len(df) == 0:
                st.info("Query executed successfully but returned no results.")
            else:
                # Display results
                st.success(f"✅ Query executed successfully! Found {len(df)} rows.")
                
                # Show data
                st.dataframe(df, use_container_width=True)
                
                # Basic statistics
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Rows", len(df))
                
                with col2:
                    st.metric("Columns", len(df.columns))
                
                with col3:
                    memory_usage = df.memory_usage(deep=True).sum()
                    st.metric("Memory Usage", f"{memory_usage / 1024:.1f} KB")
                
                # Auto-visualization for numeric data
                numeric_columns = df.select_dtypes(include=['int64', 'float64']).columns
                if len(numeric_columns) > 0:
                    st.subheader("📈 Data Visualization")
                    
                    viz_type = st.selectbox(
                        "Choose visualization type:",
                        ["Bar Chart", "Line Chart", "Scatter Plot", "Histogram"]
                    )
                    
                    if len(numeric_columns) >= 1:
                        if viz_type == "Bar Chart" and len(df) <= 50:
                            y_col = st.selectbox("Y-axis:", numeric_columns)
                            x_col = st.selectbox("X-axis:", df.columns)
                            
                            fig = px.bar(df, x=x_col, y=y_col, title=f"{y_col} by {x_col}")
                            st.plotly_chart(fig, use_container_width=True)
                        
                        elif viz_type == "Histogram":
                            col = st.selectbox("Column:", numeric_columns)
                            fig = px.histogram(df, x=col, title=f"Distribution of {col}")
                            st.plotly_chart(fig, use_container_width=True)
                
                # Export functionality
                if export_results:
                    csv = df.to_csv(index=False)
                    st.download_button(
                        label="💾 Download CSV",
                        data=csv,
                        file_name=f"query_results_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}.csv",
                        mime="text/csv"
                    )
                
                # Save to query history
                save_to_history(sql_query, len(df))
        
        else:
            st.error("❌ Query execution failed. Please check your SQL syntax.")
    
    except Exception as e:
        st.error(f"❌ Error executing query: {str(e)}")

def validate_query(sql_query):
    """Basic validation to ensure only SELECT statements are allowed."""
    # Convert to uppercase and remove extra whitespace
    query_upper = sql_query.upper().strip()
    
    # Check for potentially harmful operations
    harmful_keywords = ['DROP', 'DELETE', 'UPDATE', 'INSERT', 'ALTER', 'CREATE', 'TRUNCATE']
    
    for keyword in harmful_keywords:
        if keyword in query_upper:
            return False
    
    return True

def explain_query(sql_query):
    """Provide explanation for the SQL query."""
    st.subheader("📖 Query Explanation")
    
    try:
        # Get query execution plan
        explain_query_text = f"EXPLAIN QUERY PLAN {sql_query}"
        df = execute_query(explain_query_text)
        
        if df is not None:
            st.write("**Query Execution Plan:**")
            st.dataframe(df, use_container_width=True)
        
        # Basic query analysis
        query_upper = sql_query.upper()
        
        st.write("**Query Analysis:**")
        
        # Identify tables
        tables = []
        if "FROM players" in query_upper:
            tables.append("players")
        if "FROM matches" in query_upper:
            tables.append("matches")
        if "FROM player_stats" in query_upper:
            tables.append("player_stats")
        if "FROM series" in query_upper:
            tables.append("series")
        
        if tables:
            st.write(f"• **Tables accessed:** {', '.join(tables)}")
        
        # Identify operations
        if "JOIN" in query_upper:
            st.write("• **Joins:** This query combines data from multiple tables")
        
        if "GROUP BY" in query_upper:
            st.write("• **Aggregation:** This query groups data and performs calculations")
        
        if "ORDER BY" in query_upper:
            st.write("• **Sorting:** Results will be sorted based on specified columns")
        
        if "WHERE" in query_upper:
            st.write("• **Filtering:** This query filters data based on conditions")
        
        if "LIMIT" in query_upper:
            st.write("• **Limiting:** Results are limited to a specific number of rows")
    
    except Exception as e:
        st.error(f"Unable to explain query: {str(e)}")

def save_to_history(sql_query, result_count):
    """Save query to session history."""
    if 'query_history' not in st.session_state:
        st.session_state.query_history = []
    
    query_entry = {
        'timestamp': pd.Timestamp.now(),
        'query': sql_query,
        'result_count': result_count
    }
    
    # Keep only last 10 queries
    st.session_state.query_history.insert(0, query_entry)
    if len(st.session_state.query_history) > 10:
        st.session_state.query_history = st.session_state.query_history[:10]

def show_query_history():
    """Display query execution history."""
    st.subheader("📚 Query History")
    
    if 'query_history' in st.session_state and st.session_state.query_history:
        for i, entry in enumerate(st.session_state.query_history):
            with st.expander(f"Query {i+1} - {entry['timestamp'].strftime('%Y-%m-%d %H:%M')} ({entry['result_count']} rows)"):
                st.code(entry['query'], language='sql')
                
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("🔄 Re-run", key=f"rerun_{i}"):
                        st.session_state.sql_query = entry['query']
                        st.rerun()
                
                with col2:
                    if st.button("📋 Copy", key=f"copy_{i}"):
                        st.session_state.sql_query = entry['query']
                        st.success("Query copied to editor!")
    else:
        st.info("No query history available yet. Execute some queries to see them here!")
