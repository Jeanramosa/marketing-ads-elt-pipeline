-- Final Analytics Mart: Unified Daily Marketing Performance & CRM Attribution
CREATE OR REPLACE TABLE `analytics_marketing.mart_marketing_performance` AS
WITH paid_media_daily AS (
  SELECT
    report_date,
    channel,
    SUM(impressions) AS impressions,
    SUM(clicks) AS clicks,
    ROUND(SUM(spend_eur), 2) AS spend_eur,
    SUM(platform_conversions) AS platform_conversions
  FROM (
    SELECT * FROM `analytics_marketing.stg_google_ads`
    UNION ALL
    SELECT * FROM `analytics_marketing.stg_meta_ads`
  )
  GROUP BY
    report_date,
    channel
),

crm_daily AS (
  SELECT
    created_date AS report_date,
    channel,
    COUNT(lead_id) AS total_leads,
    SUM(is_appointment_booked) AS booked_appointments,
    ROUND(SUM(revenue_eur), 2) AS total_revenue_eur
  FROM `analytics_marketing.stg_crm_leads`
  GROUP BY
    report_date,
    channel
)

SELECT
  COALESCE(p.report_date, c.report_date) AS report_date,
  COALESCE(p.channel, c.channel) AS channel,
  COALESCE(p.impressions, 0) AS impressions,
  COALESCE(p.clicks, 0) AS clicks,
  COALESCE(p.spend_eur, 0) AS spend_eur,
  COALESCE(p.platform_conversions, 0) AS platform_conversions,
  COALESCE(c.total_leads, 0) AS crm_leads,
  COALESCE(c.booked_appointments, 0) AS booked_appointments,
  COALESCE(c.total_revenue_eur, 0) AS revenue_eur,
  -- Business KPIs
  ROUND(SAFE_DIVIDE(p.clicks, p.impressions) * 100, 2) AS ctr_pct,
  ROUND(SAFE_DIVIDE(p.spend_eur, p.clicks), 2) AS cpc_eur,
  ROUND(SAFE_DIVIDE(p.spend_eur, c.booked_appointments), 2) AS cpa_appointment_eur,
  ROUND(SAFE_DIVIDE(c.total_revenue_eur, p.spend_eur), 2) AS roas
FROM paid_media_daily p
FULL OUTER JOIN crm_daily c
  ON p.report_date = c.report_date
  AND p.channel = c.channel
ORDER BY
  report_date DESC,
  spend_eur DESC;