create DATABASE earthquake_project;

CREATE TABLE cleaned_earthquake_data (

id VARCHAR(50),

time DATETIME(3),

updated BIGINT,

latitude DOUBLE,
longitude DOUBLE,
depth_km DOUBLE,
mag DOUBLE,

magType VARCHAR(20),
place TEXT,
status VARCHAR(30),

tsunami INT,
sig INT,

net VARCHAR(20),

nst DOUBLE,
dmin DOUBLE,
rms DOUBLE,
gap DOUBLE,

types TEXT,
ids TEXT,
sources TEXT,

type VARCHAR(30),
alert VARCHAR(30),

year INT,

month VARCHAR(20),
weekday VARCHAR(20),

hour INT,

country_region VARCHAR(100),

mag_category VARCHAR(30)

);

SET GLOBAL local_infile = 1;
LOAD DATA LOCAL INFILE
'C:\Users\user\Desktop\python project\NEW BATCH 2026\Global_Seismic_Trends_Project\mysql_ready_earthquake.csv'

INTO TABLE cleaned_earthquake_data

CHARACTER SET utf8mb4

FIELDS TERMINATED BY ','
ENCLOSED BY '"'

LINES TERMINATED BY '\n'

IGNORE 1 ROWS;


SELECT COUNT(*)
FROM cleaned_earthquake_data;
SELECT *  FROM cleaned_earthquake_data LIMIT 5;

# Task 1 — Top 10 Strongest Earthquakes (mag)--
SELECT ID , TIME , COUNTRY_REGION, PLACE, MAG from cleaned_earthquake_data order by mag desc limit 10;

# Task 2 - Top 10 deepest earthquakes (depth_km)
SELECT id, time, country_region, place, depth_km, mag FROM cleaned_earthquake_data ORDER BY depth_km DESC LIMIT 10;

# Task 3 - Shallow earthquakes < 50 km and mag > 7.5
SELECT id, time, country_region, place, depth_km, mag from cleaned_earthquake_data where mag >7.5  AND depth_km < 50;

#Task 4  -  Earthquakes per country / region (Top affected area )
SELECT country_region, COUNT(*) AS total_earthquakes FROM cleaned_earthquake_data GROUP BY country_region ORDER BY total_earthquakes DESC LIMIT 10;

#Task 5  - Average Magnitude by Country
SELECT  country_region, ROUND(AVG(mag),2) AS avg_magnitude FROM cleaned_earthquake_data GROUP BY country_region ORDER BY avg_magnitude DESC LIMIT 10;

#Task 5  - Earthquake Distribution by Alert Level
SELECT alert, count(*) AS Total_earthquake FROM cleaned_earthquake_data GROUP BY alert order by Total_earthquake desc ;

#Task 6  - Tsunami vs Non-Tsunami Earthquakes
SELECT tsunami, COUNT(*) AS total_earthquakes, ROUND(AVG(mag),2) AS avg_magnitude FROM cleaned_earthquake_data GROUP BY tsunami;

#Task 7  - Yearly Earthquake Trend
SELECT year, COUNT(*) AS total_earthquakes, ROUND(AVG(mag),2) AS avg_magnitude FROM cleaned_earthquake_data GROUP BY year ORDER BY year;

#Task 8  - Monthly Earthquake Tren
SELECT month, COUNT(*) AS total_earthquakes, ROUND(AVG(mag),2) AS avg_magnitude FROM cleaned_earthquake_data GROUP BY month ORDER BY total_earthquakes DESC;

#Task 9  - Weekday Earthquake Trend
SELECT weekday, COUNT(*) AS total_earthquakes, ROUND(AVG(mag),2) AS avg_magnitude FROM cleaned_earthquake_data GROUP BY weekday ORDER BY total_earthquakes DESC;

#Task 10  Hour-wise Earthquake Trend
SELECT hour, COUNT(*) AS total_earthquakes, ROUND(AVG(mag),2) AS avg_magnitude FROM cleaned_earthquake_data GROUP BY hour ORDER BY hour desc;

#Task 11  Magnitude Category Distribution
select mag_category , COUNT(*) AS total_earthquakes, ROUND(AVG(mag),2) AS avg_magnitude FROM cleaned_earthquake_data GROUP BY mag_category order by total_earthquakes desc;

#Task 12  Country Risk Analysis (Top Countries by Average Magnitude)
SELECT country_region, COUNT(*) AS total_earthquakes, ROUND(AVG(mag),2) AS avg_magnitude FROM cleaned_earthquake_data GROUP BY country_region HAVING COUNT(*) >= 50 ORDER BY avg_magnitude DESC LIMIT 10;

#Task 13 Top 10 Most Tsunami-Prone Regions
SELECT country_region, COUNT(*) AS tsunami_events, ROUND(AVG(mag),2) AS avg_magnitude FROM cleaned_earthquake_data WHERE tsunami = 1 GROUP BY country_region ORDER BY tsunami_events DESC LIMIT 10;

#Task 14 High-Risk Earthquake Zones
SELECT country_region, COUNT(*) AS strong_quakes FROM cleaned_earthquake_data WHERE mag >= 6 GROUP BY country_region ORDER BY strong_quakes DESC LIMIT 10;

#Task 15 Depth Category Risk Analysis
SELECT
CASE
WHEN depth_km < 70 THEN 'Shallow'
WHEN depth_km BETWEEN 70 AND 300 THEN 'Intermediate'
ELSE 'Deep'
END AS depth_category, COUNT(*) AS total_earthquakes, ROUND(AVG(mag),2) AS avg_magnitude FROM cleaned_earthquake_data GROUP BY depth_category ORDER BY total_earthquakes DESC;

# Task 16 — Average Magnitude per Magnitude Type (magType)
SELECT magType, COUNT(*) AS total_earthquakes, ROUND(AVG(mag),2) AS avg_magnitude FROM cleaned_earthquake_data GROUP BY magType ORDER BY avg_magnitude DESC;

# Task 10 — Most Active Reporting Network (net)
SELECT net, COUNT(*) AS total_reports FROM cleaned_earthquake_data GROUP BY net ORDER BY total_reports DESC;

#Task 15 — Count by Earthquake Type (type)
SELECT type, COUNT(*) AS total_events FROM cleaned_earthquake_data GROUP BY type ORDER BY total_events DESC;

#Task 16 — Number of Earthquakes by Data Type (types)
SELECT types, COUNT(*) AS total_events FROM cleaned_earthquake_data GROUP BY types ORDER BY total_events DESC LIMIT 15;

#MAGNITUDE & DEPTH
#TASK 5-  Average magnitude per magnitude type
SELECT magType,ROUND(AVG(mag), 2) AS avg_magnitude FROM cleaned_earthquake_data GROUP BY magType ORDER BY avg_magnitude DESC;

# TIME ANALYSIS
# TASK 6--Year with most earthquakes
SELECT year, COUNT(*) AS total_earthquakes FROM cleaned_earthquake_data GROUP BY year ORDER BY total_earthquakes DESC LIMIT 1;

#TASK 7. Month with highest earthquakes
SELECT month, COUNT(*) AS total_earthquakes FROM cleaned_earthquake_data GROUP BY month ORDER BY total_earthquakes DESC LIMIT 1;

#TASK 8.Day of week with most earthquakes
SELECT Weekday, COUNT(*) AS total_earthquakes FROM cleaned_earthquake_data GROUP BY Weekday ORDER BY total_earthquakes DESC LIMIT 1;

#TASK  9. Earthquakes per hour
SELECT hour, COUNT(*) AS total_earthquakes FROM cleaned_earthquake_data GROUP BY hour ORDER BY hour DESC;

#TASK 10. Most active reporting network
SELECT net, COUNT(*) AS total_reports FROM cleaned_earthquake_data GROUP BY net ORDER BY total_reports DESC LIMIT 1;

#CASUALTIES & ECONOMIC LOSS  - NOT TAKEN FROM EXTRACTED DATA
# CONTINENT NOT TAKEN FROM EXTRACTED DATA

#TASK 13. Average economic loss by alert level
SELECT alert, ROUND(AVG(economic_loss), 2) AS avg_loss FROM cleaned_earthquake_data GROUP BY alert ORDER BY avg_loss DESC;
# ECNOMIC LOSS IS NOT TAKEN FROM EXTRACTED DATA

# EVENT TYPE & QUALITY METRICS
# TASK 14 -Reviewed vs automatic earthquakes
SELECT status, COUNT(*) AS total_events FROM cleaned_earthquake_data GROUP BY status;

#TASK 15. Count by earthquake type
SELECT type, COUNT(*) AS total_events FROM cleaned_earthquake_data GROUP BY type;

#TASK 16. Number of earthquakes by data type
SELECT types, COUNT(*) AS total_events FROM cleaned_earthquake_data GROUP BY types;

#TASK 17. Average RMS and gap per continent  # CONTINENT IS NOT EXTRACTED 
SELECT continent,    ROUND(AVG(rms), 3) AS avg_rms,   ROUND(AVG(gap), 2) AS avg_gap  FROM cleaned_earthquake_data GROUP BY continent ORDER BY avg_rms DESC;

#TASK 18. High station coverage events (nst threshold)
SELECT * FROM cleaned_earthquake_data WHERE nst > 50;

#TSUNAMI & ALERTS
#TASK 19. Tsunamis triggered per year
SELECT year, COUNT(*) AS tsunami_events FROM cleaned_earthquake_data WHERE tsunami = 1 GROUP BY year ORDER BY year DESC;

#TASK 20. Earthquakes by alert level
SELECT alert, COUNT(*) AS total_events FROM cleaned_earthquake_data GROUP BY alert ORDER BY total_events DESC;

#SEISMIC PATTERN & ADVANCED ANALYSIS
#TASK 21. Top 5 countries (past 10 years) highest avg magnitude
SELECT country_region, ROUND(AVG(mag), 2) AS avg_magnitude
FROM cleaned_earthquake_data
WHERE year >= (SELECT MAX(year) - 10 FROM cleaned_earthquake_data) GROUP BY country_region ORDER BY avg_magnitude DESC LIMIT 5;

#TASK 22. Countries with shallow + deep earthquakes same month
SELECT country_region, year, month FROM cleaned_earthquake_data GROUP BY country_region, year, month
HAVING 
    SUM(CASE WHEN depth_km < 70 THEN 1 ELSE 0 END) > 0
AND SUM(CASE WHEN depth_km > 300 THEN 1 ELSE 0 END) > 0;

#TASK 23. Year-over-year growth rate
SELECT year, COUNT(*) AS total_eq,
       ROUND(
         (COUNT(*) - LAG(COUNT(*)) OVER (ORDER BY year))
         / LAG(COUNT(*)) OVER (ORDER BY year) * 100, 2
       ) AS yoy_growth
FROM cleaned_earthquake_data GROUP BY year;

#TASK 24. Top 3 most active regions (frequency + magnitude)
SELECT country_region, COUNT(*) AS freq, ROUND(AVG(mag),2) AS avg_mag FROM cleaned_earthquake_data GROUP BY country_region ORDER BY freq DESC, avg_mag DESC LIMIT 3;

#LOCATION & DEPTH ANALYSIS
# TASK- 25. Avg depth near equator (±5° latitude)
SELECT country_region, ROUND(AVG(depth_km), 2) AS avg_depth FROM cleaned_earthquake_data WHERE latitude BETWEEN -5 AND 5 GROUP BY country_region;

#TASK 26 --Ratio of shallow to deep earthquakes
SELECT country_region, SUM(CASE WHEN depth_km < 70 THEN 1 ELSE 0 END) / NULLIF(SUM(CASE WHEN depth_km > 300 THEN 1 ELSE 0 END),0) AS shallow_deep_ratio
FROM cleaned_earthquake_data GROUP BY country_region;

#TASK 27. Avg magnitude difference (tsunami vs non-tsunami)
SELECT tsunami, ROUND(AVG(mag), 2) AS avg_mag FROM cleaned_earthquake_data GROUP BY tsunami;

#TASK 28. Lowest data reliability (high error margin)
SELECT * FROM cleaned_earthquake_data ORDER BY (gap + rms) DESC LIMIT 10;

#TASK 29. Consecutive earthquakes within 1 hour & 50 km
SELECT a.id AS eq1,
       b.id AS eq2,
       a.time,
       b.time,
       a.latitude,
       a.longitude
FROM cleaned_earthquake_data a JOIN cleaned_earthquake_data b ON ABS(TIMESTAMPDIFF(HOUR, a.time, b.time)) <= 1 AND a.id <> b.id;

#TASK 30. Deep-focus earthquake regions (>300 km)
SELECT country_region,COUNT(*) AS deep_events FROM cleaned_earthquake_data WHERE depth_km > 300 GROUP BY country_region ORDER BY deep_events DESC;




SELECT *  FROM cleaned_earthquake_data LIMIT 5;