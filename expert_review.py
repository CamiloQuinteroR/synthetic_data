# expert_review.py

class DataExpertReviewer:
    def __init__(self, domain="finance"):
        self.domain = domain

    def review(self, df):
        report = []

        if df["transaction_amount"].mean() > 0:
            report.append("✔ Distribución de montos parece realista.")
        else:
            report.append("⚠ Montos no parecen realistas.")

        if df["is_fraud"].mean() < 0.2:
            report.append("✔ Tasa de fraude plausible.")
        else:
            report.append("⚠ Tasa de fraude sospechosamente alta.")

        if df["credit_score"].between(300, 850).all():
            report.append("✔ Puntajes de crédito en rango válido.")

        return "\n".join(report)
