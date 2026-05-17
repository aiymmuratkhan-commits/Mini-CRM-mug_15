import json

class CircleManager:

    def __init__(self):
        self.members = []

    def add_member(self, name, city, active):
        member = {
            "name": name,
            "city": city,
            "active": active
        }
        self.members.append(member)

    def active_generator(self):
        for member in self.members:
            if member["active"] == True:
                yield member

    def export_json(self, filename):
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(self.members, file, ensure_ascii=False, indent=4)


crm = CircleManager()

crm.add_member("Aiym", "Almaty", True)
crm.add_member("Dana", "Astana", False)
crm.add_member("Ayaulym", "Taldykorgan", True)

print("Белсенді қатысушылар:")

for person in crm.active_generator():
    print(person)

crm.export_json("members.json")

print("JSON файл сақталды!")