class ClubCRM:

    def __init__(self):
        self.members = []

    def add_member(self, name, city, active):
        member = {
            "name": name,
            "city": city,
            "active": active
        }
        self.members.append(member)

    def show_members(self):
        for member in self.members:
            print("name:", member["name"])
            print("city:", member["city"])
            print("active:", member["active"])
            print()

    def active_members(self):
        print("Белсенді қатысушылар:")
        for member in self.members:
            if member["active"] == True:
                print(member["name"])


crm = ClubCRM()

crm.add_member("Aiym", "Almaty", True)
crm.add_member("Dana", "Astana", False)
crm.add_member("Ayaulym", "Taldykorgan", True)

crm.show_members()
crm.active_members()