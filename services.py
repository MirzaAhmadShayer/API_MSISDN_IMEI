from MyAPI.db import fetch_cdr
import pandas as pd

def get_cdr_data(msisdn, start_date, end_date):
    df = fetch_cdr(msisdn, start_date, end_date)

    if df.empty:
        return {
            "status": "success",
            "count": 0,
            "data": []
        }

    #FIX: Replace NaN with None
    df = df.replace({pd.NA: None, float("nan"): None})

    return {
        "status": "success",
        "count": len(df),
        "data": df.to_dict(orient="records")
    }