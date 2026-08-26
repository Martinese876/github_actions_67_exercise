import os
import pandas as pd
import datetime

dataset_name = os.environ.get("DATASET_NAME")
env = os.environ.get("ENVIRONMENT")
db_conn = os.environ.get("DB_CONNECTION_STRING")

df = pd.read_csv(f"data/{dataset_name}.csv")
processed_df = df.dropna()

actual_rows_count = len(processed_df)
timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print(
    f"[{timestamp}] [{env}] Successfully processed {actual_rows_count} rows for {dataset_name}."
)

github_output_file = os.environ.get("GITHUB_OUTPUT")
if github_output_file:
    with open(github_output_file, 'a') as f:
        f.write(f"step_outcome={actual_rows_count}\n")