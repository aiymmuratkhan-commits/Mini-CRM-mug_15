import pandas as pd

class RetentionAnalyzer:

    def __init__(self):
        self.members = []

    def add_member(self, name, city, active):
        self.members.append({
            "name": name,
            "city": city,
            "active": active
        })

    def create_dataframe(self):
        return pd.DataFrame(self.members)

    def group_by_city(self):
        df = self.create_dataframe()
        return df.groupby("city").size()

    def retention_rate(self):
        df = self.create_dataframe()

        total = len(df)
        active = df["active"].sum()

        retention = (active / total) * 100

        return retention

crm = RetentionAnalyzer()

crm.add_member("Aiym", "Almaty", True)
crm.add_member("Dana", "Astana", False)
crm.add_member("Ayaulym", "Taldykorgan", True)
crm.add_member("Aruna", "Astana", True)

print("Қала бойынша топтау:")
print(crm.group_by_city())

print()

print("Retention көрсеткіші:")
print(crm.retention_rate(), "%")