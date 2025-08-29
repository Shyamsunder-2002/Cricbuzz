import streamlit as st

def show_educational_module():
    st.title("🎓 Educational Learning Hub")
    st.markdown("Teaching database operations and cricket analytics with real-world data")
    st.markdown("---")
    
    tab1, tab2, tab3 = st.tabs(["📚 SQL Tutorials", "💻 Hands-on Practice", "📊 Data Analysis Labs"])
    
    with tab1:
        st.subheader("📚 Interactive SQL Learning")
        
        lesson_level = st.selectbox("Choose Learning Level:", [
            "Beginner - Basic Queries", 
            "Intermediate - Joins & Functions", 
            "Advanced - Analytics & Windows"
        ])
        
        if lesson_level == "Beginner - Basic Queries":
            st.subheader("🔰 Beginner SQL - Basic Queries")
            
            st.markdown("""
            ### Learning Objectives:
            - Understanding SELECT statements
            - Filtering data with WHERE
            - Sorting with ORDER BY
            - Basic aggregations (COUNT, SUM, AVG)
            """)
            
            st.code("SELECT name, country FROM players;", language='sql')
            st.write("**Exercise:** Write a query to get all player names and their roles")
            
            user_query = st.text_area("Write your SQL query:", height=100)
            
            if st.button("🚀 Run Query"):
                if user_query.strip():
                    st.success("✅ Query syntax looks good!")
                    st.info("💡 In a real implementation, this would execute against the database")
                else:
                    st.warning("Please enter a query first.")
        
        elif lesson_level == "Intermediate - Joins & Functions":
            st.subheader("🔄 Intermediate SQL - Joins & Functions")
            
            st.code("""
SELECT p.name, p.country, ps.runs, m.date
FROM players p
INNER JOIN player_stats ps ON p.player_id = ps.player_id
INNER JOIN matches m ON ps.match_id = m.match_id;""", language='sql')
            
        else:
            st.subheader("📈 Advanced SQL - Analytics & Window Functions")
            
            st.code("""
SELECT name, runs_scored, country,
       ROW_NUMBER() OVER (PARTITION BY country ORDER BY runs_scored DESC) as country_rank
FROM players;""", language='sql')
    
    with tab2:
        st.subheader("💻 Hands-on SQL Practice")
        
        st.subheader("🎯 Daily Challenges")
        
        challenges = [
            {
                "title": "Top Run Scorers",
                "description": "Find the top 5 players with highest runs scored",
                "points": 10,
                "level": "Beginner"
            },
            {
                "title": "Team Performance Analysis", 
                "description": "Calculate win percentage for each team",
                "points": 25,
                "level": "Intermediate"
            }
        ]
        
        for i, challenge in enumerate(challenges):
            with st.expander(f"Challenge {i+1}: {challenge['title']} ({challenge['level']} - {challenge['points']} points)"):
                st.write(f"**Description:** {challenge['description']}")
                
                solution_query = st.text_area(f"Your solution:", key=f"challenge_{i}")
                
                if st.button(f"Submit Challenge {i+1}", key=f"submit_{i}"):
                    if solution_query.strip():
                        st.success(f"✅ Challenge {i+1} submitted!")
                    else:
                        st.warning("Please provide a solution first.")
    
    with tab3:
        st.subheader("📊 Data Analysis Laboratory")
        
        st.markdown("""
        ### Lab Objective:
        Explore the cricket dataset to understand data distributions and patterns.
        """)
        
        analysis_type = st.selectbox("Choose Lab Exercise:", [
            "Exploratory Data Analysis",
            "Statistical Analysis", 
            "Data Visualization"
        ])
        
        if analysis_type == "Exploratory Data Analysis":
            st.write("### 📋 Dataset Overview")
            st.info("In this lab, you'll explore cricket data to understand patterns and relationships.")
            
        elif analysis_type == "Statistical Analysis":
            st.write("### 📊 Statistical Analysis Lab")
            st.info("Perform statistical tests on cricket data to derive insights.")
            
        else:
            st.write("### 📊 Data Visualization Lab")
            st.info("Create effective visualizations to communicate cricket data insights.")
