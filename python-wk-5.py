# Base class: Publication
class Publication:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    
    def show_details(self):
        print(f"Title: {self.title}, Author: {self.author}")


# Derived class: Book inherits from Publication
class Book(Publication):
    def __init__(self, title, author, pages, price):
        super().__init__(title, author)
        self.pages = pages
        self.__price = price   # Encapsulated (private) attribute
    
    # Getter method for price
    def get_price(self):
        return self.__price
    
    # Setter method for price
    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Invalid price! Price must be positive.")
    
    def show_details(self):
        super().show_details()
        print(f"Pages: {self.pages}, Price: ${self.__price}")


# Another derived class: Magazine (demonstrates polymorphism)
class Magazine(Publication):
    def __init__(self, title, author, issue):
        super().__init__(title, author)
        self.issue = issue
    
    def show_details(self):
        print(f"Magazine: {self.title}, Editor: {self.author}, Issue: {self.issue}")


# Demonstration of creating objects
book1 = Book("web development", "abrham worku", 350, 29.99)
book2 = Book("Data Science", "semira Abdu", 220, 24.50)

mag1 = Magazine("Addis Zemen", "Reporter", "Negarit")

# Using methods
book1.show_details()
print("Price of book1:", book1.get_price())
book1.set_price(32.50)  # Updating price using setter
book1.show_details()

print("----")

book2.show_details()
book2.set_price(-10)  # Attempt to set invalid price

print("----")

mag1.show_details()

# Base class
class Vehicle:
    def move(self):
        # This is a generic placeholder method
        print("This vehicle moves in its own way.")


# Derived class: Car
class Car(Vehicle):
    def move(self):
        print("Driving")


# Derived class: Plane
class Plane(Vehicle):
    def move(self):
        print("Flying")


# Derived class: Boat
class Boat(Vehicle):
    def move(self):
        print("Sailing")


# Demonstration of polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()   # Same method name, different behavior
