class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        pass


class Car(Vehicle):
    def move(self):
        return "Drive 🚗"


class Boat(Vehicle):
    def move(self):
        return "Sail 🚤"


class Plane(Vehicle):
    def move(self):
        return "Fly ✈️"


class SimpleAI:
    def choose_vehicle(self, terrain, vehicles):
        for v in vehicles:
            if terrain == "land" and isinstance(v, Car):
                return v
            elif terrain == "sea" and isinstance(v, Boat):
                return v
            elif terrain == "air" and isinstance(v, Plane):
                return v
        return None


# Create objects
car = Car("Ford", "Mustang")
boat = Boat("Ibiza", "Touring 20")
plane = Plane("Boeing", "747")

vehicles = [car, boat, plane]

# AI decision
ai = SimpleAI()
terrain = "air"   # land / sea / air

chosen_vehicle = ai.choose_vehicle(terrain, vehicles)

if chosen_vehicle:
    print(f"AI memilih {chosen_vehicle.brand} {chosen_vehicle.model}")
    print(chosen_vehicle.move())
else:
    print("AI tidak menemukan kendaraan yang cocok")
