-- 1. Create the analytics dataset in the same EU region as raw_marketing
CREATE SCHEMA IF NOT EXISTS `analytics_marketing`
OPTIONS (
  location = 'EU'
);

-- 2. Staging Google Ads: standardize campaign names and aggregate duplicates
CREATE OR REPLACE VIEW `analytics_marketing.stg_google_ads` AS
SELECT
  CAST(date AS DATE) AS report_date,
  'google' AS channel,
  LOWER(TRIM(campaign_name)) AS campaign_name,
  SUM(impressions) AS impressions,
  SUM(clicks) AS clicks,
  ROUND(SUM(cost_eur), 2) AS spend_eur,
  SUM(platform_conversions) AS platform_conversions
FROM `raw_marketing.raw_google_ads`
GROUP BY
  report_date,
  channel,
  campaign_name;

-- 3. Staging Meta Ads: standardize channel and campaign names (day is already DATE)
CREATE OR REPLACE VIEW `analytics_marketing.stg_meta_ads` AS
SELECT
  CAST(day AS DATE) AS report_date,
  CASE
    WHEN LOWER(TRIM(adset_campaign)) LIKE 'ig_%' THEN 'instagram'
    ELSE 'facebook'
  END AS channel,
  LOWER(TRIM(adset_campaign)) AS campaign_name,
  SUM(impressions) AS impressions,
  SUM(link_clicks) AS clicks,
  ROUND(SUM(amount_spent), 2) AS spend_eur,
  SUM(meta_leads) AS platform_conversions
FROM `raw_marketing.raw_meta_ads`
GROUP BY
  report_date,
  channel,
  campaign_name;

-- 4. Staging CRM Leads: handle null attributions and standardize timestamps
CREATE OR REPLACE VIEW `analytics_marketing.stg_crm_leads` AS
SELECT
  lead_id,
  DATE(created_date) AS created_date,
  COALESCE(LOWER(TRIM(utm_source)), 'unattributed') AS channel,
  lead_status,
  CASE
    WHEN lead_status = 'Appointment_Booked' THEN 1
    ELSE 0
  END AS is_appointment_booked,
  CAST(estimated_value_eur AS FLOAT64) AS revenue_eur
FROM `raw_marketing.raw_crm_leads`;