# generator.py
import numpy as np
import pandas as pd
from config import COLUMNS
from distributions import (
    bimodal_distribution,
    power_law,
    seasonal_hours,
    fraud_probability,
    bounded_normal,
    lognormal,
    categorical_sample
)

class SyntheticDataGenerator:
    def __init__(self, seed=42):
        np.random.seed(seed)

    def generate(self, n_rows=1000):
        data = {}

        # Unique keys
        data["transaction_id"] = np.arange(1, n_rows + 1)
        data["user_id"] = np.arange(100000, 100000 + n_rows)
        np.random.shuffle(data["user_id"])

        # Base demographics
        age = np.round(bimodal_distribution(n_rows, low_mean=28, high_mean=58)).astype(int)
        age = np.clip(age, 18, 85)
        gender = categorical_sample(["female", "male", "non_binary"], [0.49, 0.49, 0.02], n_rows)
        employment_status = categorical_sample(
            ["employed", "self_employed", "unemployed", "student", "retired"],
            [0.55, 0.12, 0.08, 0.15, 0.10],
            n_rows
        )

        # Account history and behavior
        account_age_days = np.round(np.random.gamma(shape=2.0, scale=365, size=n_rows)).astype(int)
        account_age_days = np.clip(account_age_days, 30, 3650)
        num_previous_transactions = np.random.poisson(lam=np.clip(account_age_days / 30, 1, 120)).astype(int)

        # Income and spending (lognormal with correlation to age/employment)
        base_income = lognormal(n_rows, mean=10.5, sigma=0.55, min_value=15000)
        income_multiplier = np.where(employment_status == "employed", 1.15, 0.85)
        income_multiplier = np.where(employment_status == "self_employed", 1.25, income_multiplier)
        income_multiplier = np.where(employment_status == "retired", 0.7, income_multiplier)
        income = base_income * income_multiplier

        avg_monthly_spend = np.clip(income * np.random.uniform(0.02, 0.15, n_rows), 50, 5000)
        balance = np.clip(income * np.random.uniform(0.1, 1.5, n_rows) - avg_monthly_spend * 6, -5000, 500000)

        # Customer segmentation based on income percentiles
        income_percentiles = np.percentile(income, [25, 60, 85])
        customer_segment = np.where(
            income <= income_percentiles[0], "basic",
            np.where(income <= income_percentiles[1], "standard",
                     np.where(income <= income_percentiles[2], "premium", "vip"))
        )

        # Transaction amounts with long-tail distribution and segment factor
        amount = power_law(n_rows)
        segment_factor = np.where(customer_segment == "vip", 2.2,
                          np.where(customer_segment == "premium", 1.6,
                          np.where(customer_segment == "standard", 1.1, 0.8)))
        transaction_amount = np.round(amount * segment_factor, 2)

        # Categorical transaction attributes
        transaction_type = categorical_sample(
            ["purchase", "transfer", "withdrawal", "payment", "refund"],
            [0.55, 0.18, 0.12, 0.12, 0.03],
            n_rows
        )
        merchant_category = categorical_sample(
            ["grocery", "electronics", "travel", "utilities", "fashion", "health", "services"],
            [0.22, 0.12, 0.08, 0.2, 0.15, 0.1, 0.13],
            n_rows
        )
        payment_method = categorical_sample(
            ["card", "bank_transfer", "cash", "wallet"],
            [0.55, 0.2, 0.1, 0.15],
            n_rows
        )
        device_type = categorical_sample(
            ["mobile", "desktop", "tablet"],
            [0.7, 0.22, 0.08],
            n_rows
        )

        # Geography (city -> country, lat/lon)
        city_catalog = [
            ("Mexico City", "MX", 19.4326, -99.1332),
            ("Bogota", "CO", 4.7110, -74.0721),
            ("Buenos Aires", "AR", -34.6037, -58.3816),
            ("Santiago", "CL", -33.4489, -70.6693),
            ("Lima", "PE", -12.0464, -77.0428),
            ("Madrid", "ES", 40.4168, -3.7038),
            ("Miami", "US", 25.7617, -80.1918)
        ]
        city_idx = np.random.randint(0, len(city_catalog), n_rows)
        city = [city_catalog[i][0] for i in city_idx]
        country = [city_catalog[i][1] for i in city_idx]
        lat = np.array([city_catalog[i][2] for i in city_idx]) + np.random.normal(0, 0.02, n_rows)
        lon = np.array([city_catalog[i][3] for i in city_idx]) + np.random.normal(0, 0.02, n_rows)

        # Time features
        hour_of_day = seasonal_hours(n_rows)
        day_of_week = categorical_sample(list(range(7)), [0.14, 0.14, 0.14, 0.14, 0.14, 0.15, 0.15], n_rows)

        # Session and basket behavior
        session_duration = np.clip(lognormal(n_rows, mean=3.2, sigma=0.6, min_value=10), 10, 7200)
        num_items = np.random.poisson(lam=np.clip(avg_monthly_spend / 200, 1, 20)).astype(int)
        discount_applied = np.random.binomial(1, np.where(customer_segment == "basic", 0.35, 0.18))
        loyalty_points = np.round(avg_monthly_spend * np.random.uniform(0.5, 1.5, n_rows)).astype(int)

        # Tenure and credit score
        tenure_years = np.clip((account_age_days / 365) + np.random.normal(0, 0.4, n_rows), 0, age - 18)
        credit_score = np.clip(300 + (age * 3) + np.log1p(income) * 8 + np.random.normal(0, 35, n_rows), 300, 850)

        # Risk and fraud
        base_risk = np.clip((transaction_amount / np.percentile(transaction_amount, 90)) * 50, 5, 100)
        risk_score = np.clip(base_risk + (device_type == "mobile") * 5 + (payment_method == "cash") * 8, 1, 100)
        is_fraud = fraud_probability(transaction_amount + risk_score)

        data["account_age_days"] = account_age_days
        data["transaction_amount"] = transaction_amount
        data["transaction_type"] = transaction_type
        data["merchant_category"] = merchant_category
        data["country"] = country
        data["city"] = city
        data["device_type"] = device_type
        data["is_fraud"] = is_fraud
        data["credit_score"] = np.round(credit_score).astype(int)
        data["income"] = np.round(income, 2)
        data["balance"] = np.round(balance, 2)
        data["num_previous_transactions"] = num_previous_transactions
        data["avg_monthly_spend"] = np.round(avg_monthly_spend, 2)
        data["payment_method"] = payment_method
        data["hour_of_day"] = hour_of_day
        data["day_of_week"] = day_of_week
        data["lat"] = np.round(lat, 5)
        data["lon"] = np.round(lon, 5)
        data["session_duration"] = np.round(session_duration, 1)
        data["num_items"] = num_items
        data["discount_applied"] = discount_applied
        data["loyalty_points"] = loyalty_points
        data["risk_score"] = np.round(risk_score, 1)
        data["employment_status"] = employment_status
        data["age"] = age
        data["gender"] = gender
        data["tenure_years"] = np.round(tenure_years, 2)
        data["customer_segment"] = customer_segment

        df = pd.DataFrame(data)
        df = df[COLUMNS]
        return df
