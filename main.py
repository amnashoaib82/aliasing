import pandas as pd
import numpy as np
from datetime import datetime
import sqlite3

database = 'database.sqlite'
conn = sqlite3.connect(database)

tables = pd.read_sql("""
SELECT *
FROM sqlite_master
WHERE type='table';
""", conn)

match_details = pd.read_sql("""
SELECT 
    m.season_id, 
    m.Match_id,
    v.Venue_Name, 
    c.City_Name, 
    t.Team_name AS Winner
FROM Match AS m
INNER JOIN Venue AS v ON m.Venue_id = v.Venue_id
INNER JOIN City AS c ON v.City_id = c.City_id
INNER JOIN Team AS t ON m.Match_Winner = t.Team_id;
""", conn)
