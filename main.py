# main.py
from generator import SyntheticDataGenerator
from expert_review import DataExpertReviewer

def main():
    generator = SyntheticDataGenerator(seed=123)
    df = generator.generate(n_rows=500)

    print("Muestra de datos:")
    print(df.head())

    reviewer = DataExpertReviewer(domain="finance")
    print("\nEvaluación del Experto:")
    print(reviewer.review(df))

    df.to_csv("synthetic_finance_data.csv", index=False)

if __name__ == "__main__":
    main()
