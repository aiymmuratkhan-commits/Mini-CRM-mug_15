import pandas as pd
import matplotlib.pyplot as plt
from fastapi import FastAPI
import uvicorn

app = FastAPI(title="CRM Participants API")

class ClubAnalyticsServer:
    def __init__(self):
        self.members = [
            {"name": "Aiym", "city": "Almaty", "active": True},
            {"name": "Dana", "city": "Astana", "active": False},
            {"name": "Ayaulym", "city": "Taldykorgan", "active": True},
            {"name": "Aruna", "city": "Astana", "active": True}
        ]

    def show_activity_chart_popup(self):
        df = pd.DataFrame(self.members)

        activity_counts = df["active"].value_counts()

        activity_counts.index = activity_counts.index.map({True: 'Белсенді', False: 'Белсенді емес'})

        plt.figure(figsize=(6, 4))
        activity_counts.plot(kind="bar", color=["#4CAF50", "#FF5722"], edgecolor="black")
        plt.title("CRM: Қатысушылардың белсенділік деңгейі")
        plt.xlabel("Қатысушы күйі")
        plt.ylabel("Саны")
        plt.xticks(rotation=0)
        plt.tight_layout()

        print("\n[INFO] Веб-сайтты (FastAPI) іске қосу үшін графикті жабыңыз...")
        plt.show()

    def api_get_all_members(self):
        return {
            "status": "success",
            "total_members": len(self.members),
            "data": self.members
        }

    def api_search_by_city(self, city: str):
        results = [m for m in self.members if m["city"].lower() == city.lower()]
        return {
            "status": "success",
            "searched_city": city,
            "found_count": len(results),
            "data": results
        }

analytics_server = ClubAnalyticsServer()

@app.get("/")
def get_all_members_api():
    return analytics_server.api_get_all_members()

@app.get("/search")
def search_members_by_city_api(city: str):
    return analytics_server.api_search_by_city(city)

if __name__ == "__main__":
    print("=== 13-14 ТАПСЫРМА (График және FastAPI Веб-сервер) ===")

    analytics_server.show_activity_chart_popup()

    uvicorn.run(app, host="127.0.0.1", port=8000)