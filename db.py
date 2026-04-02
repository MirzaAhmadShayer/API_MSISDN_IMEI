import oracledb
import pandas as pd

# ---- Backend: Oracle connection and query ----
def get_connection():
    return oracledb.connect(
        user="dwh_user03",
        password="dwh_user_123",
        dsn="192.168.61.204/dwhdb03"
    )

SQL_TEMPLATE = """
SELECT /*+ PARALLEL(M, 16) */ 
    TO_CHAR(D.DATE_VALUE, 'DD/MM/RRRR') AS DATE_VALUE, 
    M.M04_MSISDNAPARTY AS MSISDN, 
    M.M03_IMEI AS IMEI, 
    M.M02_IMSI AS IMSI
FROM L1_MSC M 
JOIN DATE_DIM D ON D.DATE_KEY = M.M07_ANSWERTIMESTAMP_KEY
WHERE M.PROCESSED_DATE BETWEEN TO_DATE(:1, 'YYYY-MM-DD') AND TO_DATE(:2, 'YYYY-MM-DD')
  AND D.DATE_VALUE BETWEEN TO_DATE(:1, 'YYYY-MM-DD') AND TO_DATE(:2, 'YYYY-MM-DD')
  AND M.M04_MSISDNAPARTY IN ({msisdns})
ORDER BY D.DATE_VALUE DESC
"""

def fetch_cdr(msisdns, start_date, end_date):
    # Create placeholders for the IN clause: :m0, :m1, etc.
    placeholders = [f":m{i}" for i in range(len(msisdns))]
    placeholder_str = ", ".join(placeholders)
    
    # Inject the placeholders into the SQL string
    sql = SQL_TEMPLATE.format(msisdns=placeholder_str)
    
    # Create the bind dictionary
    # We use the same '1' and '2' keys because they appear twice in the SQL
    binds = {
        "1": start_date, 
        "2": end_date
    }
    
    # Add each MSISDN to the dictionary
    for i, msisdn in enumerate(msisdns):
        binds[f"m{i}"] = msisdn

    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(sql, binds)
        
        # Get column names and data
        cols = [c[0] for c in cur.description]
        rows = cur.fetchall()
        
        return pd.DataFrame(rows, columns=cols)
    finally:
        cur.close()
        conn.close()