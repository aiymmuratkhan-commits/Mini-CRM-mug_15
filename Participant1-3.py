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


p1 = Participant("Aiym", "Almaty", True)
p2 = Participant("Dana", "Astana", False)

p1.show_card()
print(p1.check_data())

print()

p2.show_card()
print(p2.check_data())