import streamlit as st

# Must be first Streamlit command
st.set_page_config(
    page_title="CricBuzz LiveStats",
    page_icon="🏏", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import your modules
from _pages.home import show_home
from _pages.live_matches import show_live_matches
from _pages.top_stats import show_top_stats
from _pages.sql_queries import show_sql_queries
from _pages.crud_operations import show_crud_operations
from _pages.historical_trends import show_historical_trends
from _pages.media_broadcasting import show_media_broadcasting
from _pages.fantasy_cricket import show_fantasy_cricket
from _pages.analytics_firm import show_analytics_firm
from _pages.educational_module import show_educational_module
from _pages.betting_predictions import show_betting_predictions
from utils.db_connection import init_database

def main():
    # Initialize database
    init_database()
    
    # Sidebar navigation
    st.sidebar.title("🏏 CricBuzz Analytics")
    
    pages = {
        "🏠 Home": "home",
        "📺 Live Matches": "live_matches",
        "📊 Top Statistics": "top_stats",
        "📈 Historical Trends": "historical_trends",
        "📺 Media & Broadcasting": "media_broadcasting",
        "🎮 Fantasy Cricket": "fantasy_cricket", 
        "📈 Analytics Firm": "analytics_firm",
        "🎓 Educational Hub": "educational_module",
        "🎲 Betting & Predictions": "betting_predictions",
        "🔍 SQL Queries": "sql_queries",
        "⚙️ CRUD Operations": "crud_operations"
    }
    
    # THIS IS THE FIX - Define selected_page properly
    selected_page = st.sidebar.radio("Navigate to:", list(pages.keys()))
    page_key = pages[selected_page]
    
    # Display selected page
    if page_key == "home":
        show_home()
    elif page_key == "live_matches":
        show_live_matches()
    elif page_key == "top_stats":
        show_top_stats()
    elif page_key == "historical_trends":
        show_historical_trends()
    elif page_key == "media_broadcasting":
        show_media_broadcasting()
    elif page_key == "fantasy_cricket":
        show_fantasy_cricket()
    elif page_key == "analytics_firm":
        show_analytics_firm()
    elif page_key == "educational_module":
        show_educational_module()
    elif page_key == "betting_predictions":
        show_betting_predictions()
    elif page_key == "sql_queries":
        show_sql_queries()
    elif page_key == "crud_operations":
        show_crud_operations()

if __name__ == "__main__":
    main()
