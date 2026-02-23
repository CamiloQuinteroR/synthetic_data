# Synthetic Finance Data Generator

## Project Description

This project implements a tool for generating realistic synthetic data in the financial domain. The objective is to create a pseudorandom dataset that simulates real transactions, allowing systems and models to be tested before having access to real user data.

## Exercise Context

In many cases, we need data to test complete systems before having access to real users. This project addresses this challenge by generating synthetic data that is not simply random noise, but includes realistic distributions and complex derived relationships.

## Dataset Overview

This generator creates **realistic financial transaction datasets** simulating e-commerce and digital banking environments with 30 columns and customizable row counts.

### Data Domain: Fintech/Digital Banking

The synthetic data represents:
- **Transaction records**: Each row is a financial transaction with unique identifiers
- **Sector**: E-commerce, digital banking, and payment processing
- **Use cases**: Fraud detection, risk assessment, customer segmentation, behavioral analysis

### Data Categories Generated

| Category | Examples |
|----------|----------|
| **Transactions** | Amount (power-law), type (purchase/transfer/withdrawal), merchant category |
| **User Demographics** | Age (bimodal), gender, employment status, location (city/country/lat-lon) |
| **Financial Profile** | Income (lognormal), balance, credit score (300-850), spending patterns |
| **Behavioral** | Session duration, device type, hour of day, payment method, items per transaction |
| **Risk Metrics** | Fraud flag (correlated with amount & risk), risk score, discount usage, loyalty points |
| **Account History** | Account age in days, transaction count, tenure years, customer segment |

### Realistic Distributions

- **Power-law transaction amounts** (like real financial data with long tail)
- **Bimodal age distribution** (young professionals + older customers)
- **Seasonal hourly pattern** (peak activity at specific hours)
- **Correlated features** (income → spending → credit score, customer segment → transaction size)
- **Geographic clustering** (transactions grouped by major cities)

## Requirements Fulfilled

- ✅ **30 columns**: Structurally contains 30 different financial attributes
- ✅ **Variable row count**: Can be generated with any number of records
- ✅ **Unique keys**: Each transaction has unique `transaction_id` and `user_id`
- ✅ **Complex distributions**: Implements non-trivial distributions:
  - Bimodal distribution for age (two main clusters)
  - Power law for transaction amounts
  - Seasonal distribution for hours of day
  - Logistic probability function for fraud detection
- ✅ **Expert validation**: The `DataExpertReviewer` module evaluates if data "looks" realistic

## Project Structure

```
synthetic_data/
├── main.py                      # Main entry point
├── generator.py                 # SyntheticDataGenerator class
├── distributions.py             # Complex distribution functions
├── expert_review.py             # DataExpertReviewer class for validation
├── config.py                    # Central configuration (domain, columns)
├── requirements.txt             # Project dependencies
├── synthetic_finance_data.csv   # Output: generated data
├── .gitignore                   # Files to ignore in git
└── README.md                    # This file
```

## Main Components

### 1. `main.py`
Orchestrates data generation and validation. Generates 500 rows by default and runs expert review.

### 2. `generator.py`
Contains the `SyntheticDataGenerator` class that:
- Generates unique keys (`transaction_id`, `user_id`)
- Applies complex distributions
- Creates realistic relationships (credit_score derived from age)

### 3. `distributions.py`
Defines statistical distributions:
- **`bimodal_distribution()`**: Simulates ages with two clusters (young and seniors)
- **`power_law()`**: Generates realistic transaction amounts with long tail
- **`seasonal_hours()`**: Hourly pattern with nighttime peaks
- **`fraud_probability()`**: Correlates amounts with fraud probability

### 4. `expert_review.py`
Implements an "expert" reviewer that validates:
- That amounts have positive mean
- That fraud rate is plausible (<20%)
- That credit scores are in valid range (300-850)

### 5. `config.py`
Centralizes domain configuration and lists the 30 dataset columns.

## Installation and Execution

### Step 1: Create virtual environment
```bash
python -m venv venv
```

### Step 2: Activate virtual environment
On PowerShell (Windows):
```bash
venv\Scripts\activate
```

On bash/Linux/macOS:
```bash
source venv/bin/activate
```

### Step 3: Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the generator
```bash
python main.py
```

## Expected Output

The script generates:
1. **Data sample**: Prints the first 5 rows of the dataset
2. **Expert evaluation**: Validates that the data is realistic
3. **CSV file**: Saves all data to `synthetic_finance_data.csv`

## Usage Example

```python
from generator import SyntheticDataGenerator
from expert_review import DataExpertReviewer

# Generate data
generator = SyntheticDataGenerator(seed=42)
df = generator.generate(n_rows=1000)

# Review with expert
reviewer = DataExpertReviewer(domain="finance")
print(reviewer.review(df))

# Save data
df.to_csv("my_dataset.csv", index=False)
```

## Dependencies

- **numpy**: Numerical operations and random sampling generation
- **pandas**: Data manipulation and DataFrame structuring

See `requirements.txt` for specific versions.

## Realism Features

The dataset is not simply random noise. It includes:

- **Correlations**: credit_score increases with age
- **Complex distributions**: Bimodal ages, amounts with power law
- **Temporal patterns**: Higher activity at certain hours
- **Causal relationships**: Fraud more likely with high amounts
- **Valid ranges**: Credit scores between 300-850 (following real-world standards)

## Technical Notes

- Uses `seed=123` by default for reproducibility
- Data is generated completely in memory
- Dataset size is scalable (can generate from 10 to millions of rows)
- Compatible with Python 3.8+
