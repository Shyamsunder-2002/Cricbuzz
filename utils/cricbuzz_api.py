import requests
import streamlit as st
from typing import Dict, List, Optional, Any
import json

class CricbuzzAPI:
    def __init__(self):
        self.base_url = "https://cricbuzz-cricket.p.rapidapi.com"
        self.headers = {
            "X-RapidAPI-Key": "537402e047msh30bdd713bc2b885p16387ajsna2246005b9d2",
            "X-RapidAPI-Host": "cricbuzz-cricket.p.rapidapi.com"
        }
    
    def _make_request(self, endpoint: str) -> Optional[Dict]:
        """Make API request with error handling."""
        try:
            url = f"{self.base_url}{endpoint}"
            response = requests.get(url, headers=self.headers, timeout=10)
            
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 404:
                st.error(f"❌ Endpoint not found: {endpoint}")
                return None
            elif response.status_code == 401:
                st.error("❌ Invalid API key")
                return None
            elif response.status_code == 429:
                st.error("❌ Rate limit exceeded. Please wait and try again.")
                return None
            else:
                st.error(f"❌ API Error: {response.status_code}")
                return None
                
        except requests.exceptions.Timeout:
            st.error("❌ Request timeout")
            return None
        except requests.exceptions.RequestException as e:
            st.error(f"❌ Network error: {e}")
            return None
        except json.JSONDecodeError as e:
            st.error(f"❌ Invalid JSON response")
            return None
    
    def get_matches_list(self, match_type: str = "recent") -> Optional[Dict]:
        """Get list of matches."""
        endpoint = "/matches/v1/recent"  # We know this works!
        return self._make_request(endpoint)
    
    def get_live_matches(self) -> Optional[Dict]:
        """Get live matches."""
        return self._make_request("/matches/v1/live")
    
    def get_match_details(self, match_id: str) -> Optional[Dict]:
        """Get detailed match information."""
        endpoint = f"/mcenter/v1/{match_id}"
        return self._make_request(endpoint)
    
    def get_match_scorecard(self, match_id: str) -> Optional[Dict]:
        """Get match scorecard."""
        endpoint = f"/mcenter/v1/{match_id}/scard"
        return self._make_request(endpoint)
    
    def get_player_info(self, player_id: str) -> Optional[Dict]:
        """Get player information."""
        endpoint = f"/stats/v1/player/{player_id}"
        return self._make_request(endpoint)
    
    def search_players(self, query: str) -> Optional[Dict]:
        """Search for players."""
        endpoint = f"/stats/v1/player/search?plrN={query}"
        return self._make_request(endpoint)
    
    def get_series_list(self, series_type: str = "international") -> Optional[Dict]:
        """Get list of series."""
        endpoint = f"/series/v1/{series_type}"
        return self._make_request(endpoint)

# Initialize API instance
api = CricbuzzAPI()
