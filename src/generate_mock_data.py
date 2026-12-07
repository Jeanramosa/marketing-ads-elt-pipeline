import os
import random
from datetime import datetime, timedelta
import pandas as pd
import numpy as np


def generate_marketing_data(days: int = 90) -> None:
    os.makedirs("data/raw", exist_ok=True)
    np.random.seed(42)
    random.seed(42)

    end_date = datetime(2026, 11, 30)
    dates = [end_date - timedelta(days=i) for i in range(days)]

    # 1. Google Ads (formato fecha YYYY-MM-DD y nombres con suciedad intencional)
    google_campaigns = [
        "Search_Brand_ES",
        "search_brand_es ",
        "Search_Generic_Servicios",
        "PMax_Conversiones",
    ]
    google_rows = []

    for d in dates:
        for camp in google_campaigns:
            impressions = np.random.randint(800, 5000)
            clicks = int(impressions * np.random.uniform(0.03, 0.12))
            cost = round(clicks * np.random.uniform(0.45, 1.80), 2)
            conversions = int(clicks * np.random.uniform(0.02, 0.08))
            google_rows.append({
                "date": d.strftime("%Y-%m-%d"),
                "campaign_name": camp,
                "impressions": impressions,
                "clicks": clicks,
                "cost_eur": cost,
                "platform_conversions": conversions,
            })

    pd.DataFrame(google_rows).to_csv("data/raw/google_ads_raw.csv", index=False)

    # 2. Meta Ads (formato fecha DD/MM/YYYY distinto al de Google)
    meta_campaigns = [
        "FB_Retargeting_Web",
        "IG_Prospecting_Lookalike",
        "fb_retargeting_web",
    ]
    meta_rows = []

    for d in dates:
        for camp in meta_campaigns:
            impressions = np.random.randint(2000, 15000)
            clicks = int(impressions * np.random.uniform(0.008, 0.025))
            spend = round((impressions / 1000) * np.random.uniform(4.5, 9.0), 2)
            leads = int(clicks * np.random.uniform(0.03, 0.10))
            meta_rows.append({
                "day": d.strftime("%d/%m/%Y"),
                "adset_campaign": camp,
                "reach": int(impressions * 0.8),
                "impressions": impressions,
                "link_clicks": clicks,
                "amount_spent": spend,
                "meta_leads": leads,
            })

    pd.DataFrame(meta_rows).to_csv("data/raw/meta_ads_raw.csv", index=False)

    # 3. CRM Leads (estado real de negocio e ingresos estimados)
    sources = ["google", "facebook", "instagram", "organic", None]
    crm_rows = []

    for lead_id in range(1001, 2501):
        created_at = end_date - timedelta(
            days=random.randint(0, days - 1),
            hours=random.randint(0, 23),
        )
        source = random.choices(sources, weights=[0.40, 0.25, 0.15, 0.12, 0.08])[0]
        status = random.choices(
            ["Qualified", "Appointment_Booked", "No_Show", "Disqualified"],
            weights=[0.30, 0.35, 0.15, 0.20],
        )[0]
        revenue = round(random.uniform(120, 600), 2) if status == "Appointment_Booked" else 0.0

        crm_rows.append({
            "lead_id": f"LD-{lead_id}",
            "created_date": created_at.strftime("%Y-%m-%d %H:%M:%S"),
            "utm_source": source,
            "lead_status": status,
            "estimated_value_eur": revenue,
        })

    pd.DataFrame(crm_rows).to_csv("data/raw/crm_leads_raw.csv", index=False)
    print("CSVs generados correctamente en data/raw/")


if __name__ == "__main__":
    generate_marketing_data()