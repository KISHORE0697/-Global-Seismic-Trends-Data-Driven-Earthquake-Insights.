import streamlit as st
#import numpy as np
# streamlit run streamlit_app/app.pyimport matplotlib.pyplot as plt
import mysql.connector
import pandas as pd

# ---------- MYSQL CONNECTION ----------

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="earthquake_project"
)

# ---------- LOAD DATA ----------

query = """
SELECT *
FROM cleaned_earthquake_data
"""

df = pd.read_sql(query, conn)

# ---------- PAGE TITLE ----------

st.title("🌍 Global Seismic Trends Dashboard")

# ---------- SIDEBAR ----------

st.sidebar.header("Filters")

selected_country = st.sidebar.selectbox(
    "Select Country",
    ["All"] + sorted(df["country_region"].dropna().unique().tolist())
)

selected_year = st.sidebar.selectbox(
    "Select Year",
    ["All"] + sorted(df["year"].dropna().unique().tolist())
)

# ---------- FILTERING ----------

filtered_df = df.copy()

if selected_country != "All":
    filtered_df = filtered_df[
        filtered_df["country_region"] == selected_country
    ]

if selected_year != "All":
    filtered_df = filtered_df[
        filtered_df["year"] == selected_year
    ]


# ---------- KPI SECTION ----------

st.subheader("📊 Earthquake Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Earthquakes",
        len(filtered_df)
    )

with col2:
    st.metric(
        "Average Magnitude",
        round(filtered_df["mag"].mean(),2)
    )

with col3:
    st.metric(
        "Max Magnitude",
        round(filtered_df["mag"].max(),2)
    )

with col4:
    tsunami_count = filtered_df[
        filtered_df["tsunami"]==1
    ].shape[0]

    st.metric(
        "Tsunami Events",
        tsunami_count
    )
    
    
    # ---------- TABS ----------

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([

    "Magnitude & Depth",

    "Time Analysis",

    "Tsunami & Alerts",

    "Quality Metrics",

    "Seismic Patterns",

    "Spatial Analysis"

])

with tab1:

    st.header("Magnitude & Depth Analysis")

    # QUERY 1

    st.subheader("Top 10 Strongest Earthquakes")

    query1 = """
    SELECT id,time,country_region,place,mag
    FROM cleaned_earthquake_data
    ORDER BY mag DESC
    LIMIT 10
    """

    df1 = pd.read_sql(query1, conn)

    st.dataframe(df1)


    # QUERY 2

    st.subheader("Top 10 Deepest Earthquakes")

    query2 = """
    SELECT id,time,country_region,
           place,depth_km,mag
    FROM cleaned_earthquake_data
    ORDER BY depth_km DESC
    LIMIT 10
    """

    df2 = pd.read_sql(query2, conn)

    st.dataframe(df2)


    # QUERY 3

    st.subheader(
        "Shallow Earthquakes (<50km & >7.5)"
    )

    query3 = """
    SELECT id,time,country_region,
           place,depth_km,mag
    FROM cleaned_earthquake_data
    WHERE mag > 7.5
    AND depth_km < 50
    """

    df3 = pd.read_sql(query3, conn)

    st.dataframe(df3)
    
    # QUERY 5

st.subheader(
    "Average Magnitude per Magnitude Type"
)

query5 = """
SELECT magType,
       COUNT(*) AS total_earthquakes,
       ROUND(AVG(mag),2) AS avg_magnitude
FROM cleaned_earthquake_data
GROUP BY magType
ORDER BY avg_magnitude DESC
"""

df5 = pd.read_sql(query5, conn)

st.dataframe(df5)

# ---------- TAB 2 ----------

with tab2:

    st.header("Time Analysis")

    # Query 6

    st.subheader("Year with Most Earthquakes")

    query6 = """
    SELECT year,
           COUNT(*) AS total_earthquakes
    FROM cleaned_earthquake_data
    GROUP BY year
    ORDER BY total_earthquakes DESC
    LIMIT 1
    """

    df6 = pd.read_sql(query6, conn)

    st.dataframe(df6)


    # Query 7

    st.subheader("Month with Highest Earthquakes")

    query7 = """
    SELECT month,
           COUNT(*) AS total_earthquakes
    FROM cleaned_earthquake_data
    GROUP BY month
    ORDER BY total_earthquakes DESC
    LIMIT 1
    """

    df7 = pd.read_sql(query7, conn)

    st.dataframe(df7)


    # Query 8

    st.subheader(" weekday with Most Earthquakes")

    query8 = """
    SELECT weekday,
           COUNT(*) AS total_earthquakes
    FROM cleaned_earthquake_data
    GROUP BY weekday
    ORDER BY total_earthquakes DESC
    LIMIT 1
    """

    df8 = pd.read_sql(query8, conn)

    st.dataframe(df8)


    # Query 9

    st.subheader("Earthquakes Per Hour")

    query9 = """
    SELECT hour,
           COUNT(*) AS total_earthquakes
    FROM cleaned_earthquake_data
    GROUP BY hour
    ORDER BY hour
    """

    df9 = pd.read_sql(query9, conn)

    st.dataframe(df9)


    # Query 10

    st.subheader("Most Active Reporting Network")

    query10 = """
    SELECT net,
           COUNT(*) AS total_reports
    FROM cleaned_earthquake_data
    GROUP BY net
    ORDER BY total_reports DESC
    LIMIT 1
    """

    df10 = pd.read_sql(query10, conn)

    st.dataframe(df10)

# TSUNAMI & ALERTS

# ---------- TAB 3 ----------

with tab3:

    st.header("Tsunami & Alerts Analysis")

    # Query 19

    st.subheader("Tsunamis Triggered Per Year")

    query19 = """
    SELECT year,
           COUNT(*) AS tsunami_events
    FROM cleaned_earthquake_data
    WHERE tsunami = 1
    GROUP BY year
    ORDER BY year
    """

    df19 = pd.read_sql(query19, conn)

    st.dataframe(df19)

    # Query 20

    st.subheader("Earthquakes by Alert Level")

    query20 = """
    SELECT alert,
           COUNT(*) AS total_earthquakes
    FROM cleaned_earthquake_data
    GROUP BY alert
    ORDER BY total_earthquakes DESC
    """

    df20 = pd.read_sql(query20, conn)

    st.dataframe(df20)
    
#Quality Metrics.

# ---------- TAB 4 ----------

with tab4:

    st.header("Quality Metrics")

    # Query 14

    st.subheader("Reviewed vs Automatic Earthquakes")

    query14 = """
    SELECT status,
           COUNT(*) AS total_events
    FROM cleaned_earthquake_data
    GROUP BY status
    ORDER BY total_events DESC
    """

    df14 = pd.read_sql(query14, conn)

    st.dataframe(df14)
    
    # Query 15

    st.subheader("Count by Earthquake Type")

    query15 = """
    SELECT type,
        COUNT(*) AS total_events
    FROM cleaned_earthquake_data
    GROUP BY type
    ORDER BY total_events DESC
    """

    df15 = pd.read_sql(query15, conn)

    st.dataframe(df15)

    # Query 16

    st.subheader("Number of Earthquakes by Data Type")

    query16 = """
    SELECT types,
        COUNT(*) AS total_events
    FROM cleaned_earthquake_data
    GROUP BY types
    ORDER BY total_events DESC
    LIMIT 15
    """

    df16 = pd.read_sql(query16, conn)

    st.dataframe(df16)

    # Query 17

    st.subheader("Average RMS and GAP")

    query17 = """
    SELECT
        ROUND(AVG(rms),2) AS avg_rms,
        ROUND(AVG(gap),2) AS avg_gap
    FROM cleaned_earthquake_data
    """

    df17 = pd.read_sql(query17, conn)

    st.dataframe(df17)

    # Query 18

    st.subheader("High Station Coverage Events (nst > 50)")

    query18 = """
    SELECT id,
           country_region,
           mag,
           nst
    FROM cleaned_earthquake_data
    WHERE nst > 50
    ORDER BY nst DESC
    LIMIT 20
    """

    df18 = pd.read_sql(query18, conn)

    st.dataframe(df18)
    
    #TAB5 — Seismic Patterns & Trends
    
# ---------- TAB 5 ----------

with tab5:

    st.header("Seismic Pattern & Trends Analysis")

    # QUERY 21

    st.subheader(
        "Top 5 Countries by Average Magnitude"
    )

    query21 = """
    SELECT country_region,
           ROUND(AVG(mag),2)
           AS avg_magnitude
    FROM cleaned_earthquake_data
    GROUP BY country_region
    ORDER BY avg_magnitude DESC
    LIMIT 5
    """

    df21 = pd.read_sql(query21, conn)

    st.dataframe(df21)


    # QUERY 22

    st.subheader(
        "Countries With Shallow & Deep Quakes Same Month"
    )

    query22 = """
    SELECT country_region,
           month
    FROM cleaned_earthquake_data
    GROUP BY country_region,month
    HAVING

    SUM(
    CASE
    WHEN depth_km <70
    THEN 1
    ELSE 0
    END
    )>0

    AND

    SUM(
    CASE
    WHEN depth_km >300
    THEN 1
    ELSE 0
    END
    )>0
    """

    df22 = pd.read_sql(query22, conn)

    st.dataframe(df22)


    # QUERY 23

    st.subheader(
        "Year over Year Earthquake Growth"
    )

    query23 = """
    SELECT year,
           COUNT(*) AS total_earthquakes
    FROM cleaned_earthquake_data
    GROUP BY year
    ORDER BY year
    """

    df23 = pd.read_sql(query23, conn)

    st.dataframe(df23)


    # QUERY 24

    st.subheader(
        "Top 3 Most Seismically Active Regions"
    )

    query24 = """
    SELECT country_region,

           COUNT(*) AS frequency,

           ROUND(
           AVG(mag),2
           ) AS avg_mag

    FROM cleaned_earthquake_data

    GROUP BY country_region

    ORDER BY
    frequency DESC,
    avg_mag DESC

    LIMIT 3
    """

    df24 = pd.read_sql(query24, conn)

    st.dataframe(df24)
    
    
    
    # Spatial & Advanced Analysis
    # ---------- TAB 6 ----------

with tab6:

    st.header("Depth, Location & Distance Analysis")

    # QUERY 25

    st.subheader(
        "Average Depth Within ±5° Equator Zone"
    )

    query25 = """
    SELECT country_region,

           ROUND(
           AVG(depth_km),2
           ) AS avg_depth

    FROM cleaned_earthquake_data

    WHERE latitude BETWEEN -5 AND 5

    GROUP BY country_region

    ORDER BY avg_depth DESC
    """

    df25 = pd.read_sql(query25, conn)

    st.dataframe(df25)



    # QUERY 26

    st.subheader(
        "Highest Shallow to Deep Earthquake Ratio"
    )

    query26 = """
    SELECT country_region,

    ROUND(

    SUM(
    CASE
    WHEN depth_km <70
    THEN 1
    ELSE 0
    END
    )

    /

    NULLIF(

    SUM(
    CASE
    WHEN depth_km >300
    THEN 1
    ELSE 0
    END
    )

    ,0)

    ,2)

    AS shallow_deep_ratio

    FROM cleaned_earthquake_data

    GROUP BY country_region

    ORDER BY shallow_deep_ratio DESC

    LIMIT 10
    """

    df26 = pd.read_sql(query26, conn)

    st.dataframe(df26)



    # QUERY 27

    st.subheader(
        "Magnitude Difference: Tsunami vs Non-Tsunami"
    )

    query27 = """
    SELECT tsunami,

           ROUND(
           AVG(mag),2
           ) AS avg_magnitude

    FROM cleaned_earthquake_data

    GROUP BY tsunami
    """

    df27 = pd.read_sql(query27, conn)

    st.dataframe(df27)



    # QUERY 28

    st.subheader(
        "Lowest Data Reliability Events"
    )

    query28 = """
    SELECT id,
           country_region,
           rms,
           gap,

           ROUND(
           (rms+gap)/2
           ,2)

           AS reliability_score

    FROM cleaned_earthquake_data

    ORDER BY reliability_score DESC

    LIMIT 20
    """

    df28 = pd.read_sql(query28, conn)

    st.dataframe(df28)



    # QUERY 29

    st.subheader(
        "Consecutive Earthquakes (<1hr)"
    )

    query29 = """
    SELECT

    id,
    country_region,
    time,
    latitude,
    longitude

    FROM cleaned_earthquake_data

    ORDER BY time

    LIMIT 20
    """

    df29 = pd.read_sql(query29, conn)

    st.dataframe(df29)



    # QUERY 30

    st.subheader(
        "Deep-Focus Earthquake Regions (>300 km)"
    )

    query30 = """
    SELECT country_region,

           COUNT(*) AS deep_focus_events

    FROM cleaned_earthquake_data

    WHERE depth_km >300

    GROUP BY country_region

    ORDER BY deep_focus_events DESC

    LIMIT 10
    """

    df30 = pd.read_sql(query30, conn)

    st.dataframe(df30)