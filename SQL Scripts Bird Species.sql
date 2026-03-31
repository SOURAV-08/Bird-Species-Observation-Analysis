-- 1. Create the Database
CREATE DATABASE IF NOT EXISTS Bird_Project;

USE Bird_Project;


SELECT COUNT(*) AS Total_Rows FROM Bird_Observations;

SELECT 
	Ecosystem_Source,
    COUNT(DISTINCT Common_Name) AS Unique_Species_Count,
    COUNT(*) AS Total_Sightings
FROM bird_observations
GROUP BY Ecosystem_Source;

SELECT 
    CASE 
        WHEN Temperature < 50 THEN 'Cold (<50°F)'
        WHEN Temperature BETWEEN 50 AND 80 THEN 'Moderate (50-80°F)'
        ELSE 'Hot (>80°F)'
    END AS Temp_Range,
    COUNT(*) AS Bird_Count
FROM bird_observations
GROUP BY Temp_Range
ORDER BY Bird_Count DESC;


SELECT 
    Common_Name, 
    Ecosystem_Source, 
    COUNT(*) AS Total_Sightings
FROM bird_observations
WHERE PIF_Watchlist_Status = 'True'
GROUP BY Common_Name, Ecosystem_Source
ORDER BY Total_Sightings DESC
LIMIT 5;

