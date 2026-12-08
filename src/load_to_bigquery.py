import os
from dotenv import load_dotenv
from google.cloud import bigquery

# Load environment variables from the local .env file
load_dotenv()

PROJECT_ID = os.getenv("GCP_PROJECT_ID")
DATASET_ID = "raw_marketing"

if not PROJECT_ID:
    raise ValueError("Missing GCP_PROJECT_ID environment variable. Check your .env file.")


def create_dataset_if_not_exists(client: bigquery.Client, dataset_id: str) -> None:
    """Create the BigQuery dataset if it does not already exist."""
    dataset_ref = f"{client.project}.{dataset_id}"
    dataset = bigquery.Dataset(dataset_ref)
    dataset.location = "EU"  # European region
    client.create_dataset(dataset, exists_ok=True)
    print(f"Dataset '{dataset_id}' is ready in BigQuery.")


def load_csv_to_bigquery(
    client: bigquery.Client,
    csv_path: str,
    table_name: str,
) -> None:
    """Load a local CSV file into a BigQuery raw table, overwriting existing data."""
    table_id = f"{client.project}.{DATASET_ID}.{table_name}"

    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.CSV,
        skip_leading_rows=1,
        autodetect=True,  # Automatically infer schema for raw ingestion
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,  # Full refresh on each run
    )

    with open(csv_path, "rb") as source_file:
        job = client.load_table_from_file(source_file, table_id, job_config=job_config)

    job.result()  # Wait for the load job to complete
    table = client.get_table(table_id)
    print(f"Loaded {table.num_rows} rows into '{table_id}'.")


def main() -> None:
    """Orchestrate the ingestion of raw marketing CSVs into BigQuery."""
    client = bigquery.Client(project=PROJECT_ID)
    create_dataset_if_not_exists(client, DATASET_ID)

    files_to_load = {
        "data/raw/google_ads_raw.csv": "raw_google_ads",
        "data/raw/meta_ads_raw.csv": "raw_meta_ads",
        "data/raw/crm_leads_raw.csv": "raw_crm_leads",
    }

    for csv_path, table_name in files_to_load.items():
        load_csv_to_bigquery(client, csv_path, table_name)


if __name__ == "__main__":
    main()