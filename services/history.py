from pathlib import Path
from datetime import datetime
import pandas as pd

PATH = Path("data/search_history.csv")

def save_history(city, query, intent, count, source):
    PATH.parent.mkdir(exist_ok=True)
    row = pd.DataFrame([{
        "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "city": city,
        "query": query,
        "intent": intent,
        "results": count,
        "source": source,
    }])

    if PATH.exists():
        old = pd.read_csv(PATH)
        df = pd.concat([old, row], ignore_index=True)
    else:
        df = row
    df.to_csv(PATH, index=False)

def read_history():
    if PATH.exists():
        return pd.read_csv(PATH)
    return pd.DataFrame(columns=["time", "city", "query", "intent", "results", "source"])
