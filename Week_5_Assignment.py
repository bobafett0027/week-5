import random

# --- PART 1: Superhero Class and Inheritance (Encapsulation/Polymorphism) ---

class Superhero:
    """
    Base class for all Superheroes.
    Demonstrates attributes, constructor, and basic methods.
    """
    def __init__(self, name: str, main_power: str, alter_ego: str, health: int = 100):
        # Attributes initialized via constructor (Encapsulation)
        self.name = name
        self.main_power = main_power
        self.alter_ego = alter_ego
        self._health = health # Protected attribute

    def use_power(self) -> str:
        """A generic method for using a power."""
        return f"{self.name} unleashes a massive blast of {self.main_power}!"

    def take_damage(self, amount: int):
        """Reduces the hero's health."""
        self._health -= amount
        if self._health <= 0:
            print(f"🚨 {self.name} has been defeated!")
            self._health = 0
        else:
            print(f"💥 {self.name} took {amount} damage. Health remaining: {self._health}.")

    def status_report(self):
        """Prints the current status of the hero."""
        print(f"\n--- {self.name} ({self.alter_ego}) ---")
        print(f"Power: {self.main_power}")
        print(f"Health: {self._health}/100")


class ElementalHero(Superhero):
    """
    Subclass that inherits from Superhero and specializes in elemental control.
    Demonstrates inheritance and method override (Polymorphism).
    """
    def __init__(self, name: str, main_power: str, alter_ego: str, element: str, mastery_level: int = 5):
        # Call the base class constructor
        super().__init__(name, main_power, alter_ego)
        self.element = element
        self.mastery_level = mastery_level

    # Overriding the base class method (Polymorphism)
    def use_power(self) -> str:
        """A specialized method for using elemental power."""
        if self.mastery_level >= 5:
            return f"🌪️ {self.name} commands the force of {self.element} with supreme mastery!"
        else:
            return f"💧 {self.name} weakly attempts to control {self.element}..."

# Create objects (Instances) of the classes
print("--- Part 1: Superhero Objects and Inheritance ---")
hero1 = Superhero("Captain Comet", "Cosmic Energy", "Arthur Glenn")
hero2 = ElementalHero("Aqualux", "Hydrokinesis", "Mia Shore", "Water", mastery_level=8)

hero1.status_report()
print(f"Action: {hero1.use_power()}")
hero1.take_damage(20)

hero2.status_report()
print(f"Action: {hero2.use_power()}")
hero2.take_damage(90)
hero2.take_damage(10)


# --- PART 2: Polymorphism Challenge (Movable Objects) ---

print("\n\n--- Part 2: Polymorphism Challenge (Vehicles/Animals) ---")

class Movable:
    """Base class defining the common action 'move'."""
    def move(self):
        """This method must be implemented by subclasses."""
        raise NotImplementedError("Subclass must implement abstract method 'move'")

class Car(Movable):
    """Car moves by driving."""
    def move(self):
        return "Driving 🚗 down the highway."

class Plane(Movable):
    """Plane moves by flying."""
    def move(self):
        return "Flying ✈️ through the clouds."

class Submarine(Movable):
    """Submarine moves by submerging."""
    def move(self):
        return "Submerging 🚢 deep below the waves."

class Hummingbird(Movable):
    """Hummingbird moves by hovering."""
    def move(self):
        return "Hovering 🐦 mid-air."

# Create a list of different movable objects
movable_objects = [
    Car(),
    Plane(),
    Submarine(),
    Hummingbird(),
    Car(), # Added another Car instance
]

print("\nExecuting the 'move()' method on various objects:")

# Loop through the list and call the 'move' method on each object
# The same function call (object.move()) produces different results
# depending on the object type (Polymorphism: many forms).
for item in movable_objects:
    print(f"The {item.__class__.__name__} is {item.move()}")