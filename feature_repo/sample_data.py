# sample_data.py
import pandas as pd
from datetime import datetime, timedelta, timezone

MY_SRN = "PES2UG24AM165" 

df = pd.DataFrame({
    "user_id": [MY_SRN, "S2", "S3"],
    "event_timestamp": [datetime.now(timezone.utc) - timedelta(hours=i) for i in range(3)],
    "feature_1": [0.42, 0.77, 0.15],
    "feature_2": [1.1, 2.4, 0.9],
    "feature_3": [5.5, 3.2, 8.1],  # Extension task feature
})
df.to_parquet("data/user_features.parquet")