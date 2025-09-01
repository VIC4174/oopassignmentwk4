class Smartphone:
    def __init__(self, storage, battery):
        self._storage = storage
        self.__battery = battery

    def get_battery(self):
        return self.__battery

    def set_battery(self, new_capacity):
        self.__battery = new_capacity

    def description(self):
        return f"This smartphone has {self._storage} storage and {self.__battery} battery."
    

class Redmi(Smartphone):
    def description(self):
        return f"Redmi device: {self._storage} storage, battery {self.get_battery()}"


class Samsung(Smartphone):
    def description(self):
        return f"Samsung flagship: {self._storage} storage, battery {self.get_battery()}"


redmi = Redmi("128GB", "4000mAh")
samsung = Samsung("256GB", "5000mAh")

print(redmi.description())
print(samsung.description())

redmi.set_battery("4500mAh")
print("After update:", redmi.get_battery())
