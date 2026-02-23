# distributions.py
import numpy as np

def bimodal_distribution(n, low_mean=20, high_mean=60):
    cluster = np.random.choice([0, 1], size=n, p=[0.6, 0.4])
    return np.where(
        cluster == 0,
        np.random.normal(low_mean, 5, n),
        np.random.normal(high_mean, 8, n)
    )

def power_law(n, alpha=2.5):
    return (np.random.pareto(alpha, n) + 1) * 10

def seasonal_hours(n):
    base = np.random.normal(14, 4, n)
    night_boost = np.random.choice([0, 1], size=n, p=[0.7, 0.3])
    return np.clip(base + night_boost * 6, 0, 23).astype(int)

def fraud_probability(amount):
    prob = 1 / (1 + np.exp(-0.02 * (amount - 100)))
    return np.random.binomial(1, prob)


def bounded_normal(n, mean, sd, low, high):
    values = np.random.normal(mean, sd, n)
    return np.clip(values, low, high)


def lognormal(n, mean=10.5, sigma=0.6, min_value=0):
    values = np.random.lognormal(mean=mean, sigma=sigma, size=n)
    return np.maximum(values, min_value)


def categorical_sample(options, probs, n):
    return np.random.choice(options, size=n, p=probs)
