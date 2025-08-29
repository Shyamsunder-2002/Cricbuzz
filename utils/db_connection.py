import sqlite3
import pandas as pd
import streamlit as st
from typing import Optional, List, Dict, Any
import os

# Database configuration
DATABASE_PATH = "cricket_analytics.db"

def get_db_connection():
    """Create and return database connection."""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        conn.row_factory = sqlite3.Row  # Enable column access by name
        return conn
    except sqlite3.Error as e:
        st.error(f"Database connection error: {e}")
        return None

def init_database():
    """Initialize database with required tables."""
    conn = get_db_connection()
    if conn is None:
        return False
    
    try:
        cursor = conn.cursor()
        
        # Players table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS players (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_id TEXT UNIQUE,
                name TEXT NOT NULL,
                country TEXT,
                role TEXT,
                batting_style TEXT,
                bowling_style TEXT,
                matches_played INTEGER DEFAULT 0,
                runs_scored INTEGER DEFAULT 0,
                wickets_taken INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Matches table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS matches (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                match_id TEXT UNIQUE,
                series_name TEXT,
                match_type TEXT,
                venue TEXT,
                date TEXT,
                team1 TEXT,
                team2 TEXT,
                status TEXT,
                winner TEXT,
                match_data TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Player statistics table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS player_stats (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_id TEXT,
                match_id TEXT,
                runs INTEGER DEFAULT 0,
                balls_faced INTEGER DEFAULT 0,
                fours INTEGER DEFAULT 0,
                sixes INTEGER DEFAULT 0,
                wickets INTEGER DEFAULT 0,
                overs_bowled REAL DEFAULT 0,
                runs_conceded INTEGER DEFAULT 0,
                strike_rate REAL DEFAULT 0,
                economy_rate REAL DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (player_id) REFERENCES players (player_id),
                FOREIGN KEY (match_id) REFERENCES matches (match_id)
            )
        ''')
        
        # Series table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS series (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                series_id TEXT UNIQUE,
                series_name TEXT,
                series_type TEXT,
                start_date TEXT,
                end_date TEXT,
                teams TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        return True
        
    except sqlite3.Error as e:
        st.error(f"Database initialization error: {e}")
        return False
    finally:
        conn.close()

def execute_query(query: str, params: Optional[tuple] = None) -> Optional[pd.DataFrame]:
    """Execute SELECT query and return DataFrame."""
    conn = get_db_connection()
    if conn is None:
        return None
    
    try:
        df = pd.read_sql_query(query, conn, params=params or ())
        return df
    except Exception as e:
        st.error(f"Query execution error: {e}")
        return None
    finally:
        conn.close()

def execute_non_query(query: str, params: Optional[tuple] = None) -> bool:
    """Execute INSERT/UPDATE/DELETE query."""
    conn = get_db_connection()
    if conn is None:
        return False
    
    try:
        cursor = conn.cursor()
        cursor.execute(query, params or ())
        conn.commit()
        return True
    except sqlite3.Error as e:
        st.error(f"Query execution error: {e}")
        return False
    finally:
        conn.close()

def insert_player(player_data: Dict[str, Any]) -> bool:
    """Insert player data into database."""
    query = '''
        INSERT OR REPLACE INTO players 
        (player_id, name, country, role, batting_style, bowling_style, 
         matches_played, runs_scored, wickets_taken, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
    '''
    params = (
        player_data.get('player_id'),
        player_data.get('name'),
        player_data.get('country'),
        player_data.get('role'),
        player_data.get('batting_style'),
        player_data.get('bowling_style'),
        player_data.get('matches_played', 0),
        player_data.get('runs_scored', 0),
        player_data.get('wickets_taken', 0)
    )
    return execute_non_query(query, params)

def insert_match(match_data: Dict[str, Any]) -> bool:
    """Insert match data into database."""
    query = '''
        INSERT OR REPLACE INTO matches 
        (match_id, series_name, match_type, venue, date, team1, team2, status, winner, match_data)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    '''
    params = (
        match_data.get('match_id'),
        match_data.get('series_name'),
        match_data.get('match_type'),
        match_data.get('venue'),
        match_data.get('date'),
        match_data.get('team1'),
        match_data.get('team2'),
        match_data.get('status'),
        match_data.get('winner'),
        str(match_data.get('match_data', {}))
    )
    return execute_non_query(query, params)

def get_all_players() -> Optional[pd.DataFrame]:
    """Get all players from database."""
    query = "SELECT * FROM players ORDER BY name"
    return execute_query(query)

def get_all_matches() -> Optional[pd.DataFrame]:
    """Get all matches from database."""
    query = "SELECT * FROM matches ORDER BY date DESC"
    return execute_query(query)

def delete_player(player_id: str) -> bool:
    """Delete player from database."""
    query = "DELETE FROM players WHERE player_id = ?"
    return execute_non_query(query, (player_id,))

def delete_match(match_id: str) -> bool:
    """Delete match from database."""
    query = "DELETE FROM matches WHERE match_id = ?"
    return execute_non_query(query, (match_id,))
