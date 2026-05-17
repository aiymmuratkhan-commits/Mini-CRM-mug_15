import json
import pandas as pd
import matplotlib.pyplot as plt
from fastapi import FastAPI
import uvicorn


# =========================
# 1-3: Participant
# =========================
class Participant:
    def __init__(self, name, city, active):
        self.name = name
        self.city = city
        self.active = active

    def check_data(self):
        if self.name == "":
            return "name бос!"

        if self.city == "":
            return "city бос!"

        if not isinstance(self.active, bool):
            return "active True немесе False болуы керек!"

        return "Деректер дұрыс"

    def show_card(self):
        print("name:", self.name)
        print("city:", self.city)
        print("active:", self.active)


# =========================
# 4-6: ClubCRM
# =========================
class ClubCRM:
    def __init__(self):
        self.members = []

    def add_member(self, name, city, active):
        self.members.append({
            "name": name,
            "city": city,
            "active": active
        })

    def show_members(self):
        for m in self.members:
            print("name:", m["name"])
            print("city:", m["city"])
            print("active:", m["active"])
            print()

    def active_members(self):
        print("Белсенді қатысушылар:")
        for m in self.members:
            if m["active"]:
                print(m["name"])


# =========================
# 7-8: Generator + JSON
# =========================
class CircleManager:
    def __init__(self):
        self.members = []

    def add_member(self, name, city, active):
        self.members.append({
            "name": name,
            "city": city,
            "active": active
        })

    def active_generator(self):
        for m in self.members:
            if m["active"]:
                yield m

    def export_json(self, filename):
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(self.members, f, ensure_ascii=False, indent=4)


# =========================
# 9-12: Pandas analytics
# =========================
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
        return self.create_dataframe().groupby("city").size()

    def retention_rate(self):
        df = self.create_dataframe()
        return (df["active"].sum() / len(df)) * 100


# =========================
# 13-14: FastAPI + Chart
# =========================
class ClubAnalyticsServer:
    def __init__(self):
        self.members = [
            {"name": "Aiym", "city": "Almaty", "active": True},
            {"name": "Dana", "city": "Astana", "active": False},
            {"name": "Ayaulym", "city": "Taldykorgan", "active": True},
            {"name": "Aruna", "city": "Astana", "active": True}
        ]

    def show_activity_chart(self):
        df = pd.DataFrame(self.members)

        counts = df["active"].value_counts()
        counts.index = counts.index.map({True: "Белсенді", False: "Белсенді емес"})

        plt.figure(figsize=(6, 4))
        counts.plot(kind="bar", edgecolor="black")
        plt.title("Қатысушылар белсенділігі")
        plt.xlabel("Күйі")
        plt.ylabel("Саны")
        plt.xticks(rotation=0)

        plt.show()

    def api_get_all(self):
        return {
            "status": "success",
            "total": len(self.members),
            "data": self.members
        }

    def api_search_city(self, city: str):
        res = [m for m in self.members if m["city"].lower() == city.lower()]
        return {
            "status": "success",
            "city": city,
            "found": len(res),
            "data": res
        }


# =========================
# FASTAPI APP
# =========================
app = FastAPI(title="CRM API")
server = ClubAnalyticsServer()


@app.get("/")
def get_all():
    return server.api_get_all()


@app.get("/search")
def search(city: str):
    return server.api_search_city(city)


# =========================
# MAIN RUN (ВСЁ ОДНО МЕСТО)
# =========================
if __name__ == "__main__":

    print("=== DEMO PART 1-12 ===")

    p1 = Participant("Aiym", "Almaty", True)
    p2 = Participant("Dana", "Astana", False)

    p1.show_card()
    print(p1.check_data())
    print()

    p2.show_card()
    print(p2.check_data())

    print("\n=== CRM ===")
    crm = ClubCRM()
    crm.add_member("Aiym", "Almaty", True)
    crm.add_member("Dana", "Astana", False)
    crm.show_members()
    crm.active_members()

    print("\n=== GENERATOR + JSON ===")
    cm = CircleManager()
    cm.add_member("Aiym", "Almaty", True)
    cm.add_member("Dana", "Astana", False)
    cm.add_member("Ayaulym", "Taldykorgan", True)

    for m in cm.active_generator():
        print(m)

    cm.export_json("members.json")
    print("JSON saved")

    print("\n=== ANALYTICS ===")
    ra = RetentionAnalyzer()
    ra.add_member("Aiym", "Almaty", True)
    ra.add_member("Dana", "Astana", False)
    ra.add_member("Ayaulym", "Taldykorgan", True)

    print(ra.group_by_city())
    print("Retention:", ra.retention_rate())

    print("\n=== CHART ===")
    server.show_activity_chart()

    print("\n=== FASTAPI START ===")
    uvicorn.run(app, host="127.0.0.1", port=8000)