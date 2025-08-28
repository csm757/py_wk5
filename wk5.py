class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage

    def make_call(self, number):
        print(f"{self.brand} {self.model} is calling {number} 📞")

    def special_feature(self):
        print(f"{self.brand} {self.model} has basic smartphone features 📱")


# Child Class 1
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, cooling_system):
        super().__init__(brand, model, storage)
        self.cooling_system = cooling_system

    # Override special_feature
    def special_feature(self):
        print(f"{self.brand} {self.model} plays games 🎮 with {self.cooling_system} cooling")


# Child Class 2
class CameraPhone(Smartphone):
    def __init__(self, brand, model, storage, camera_megapixels):
        super().__init__(brand, model, storage)
        self.camera_megapixels = camera_megapixels

    # Override special_feature
    def special_feature(self):
        print(f"{self.brand} {self.model} takes amazing {self.camera_megapixels}MP photos 📸")


# Child Class 3
class FoldablePhone(Smartphone):
    def __init__(self, brand, model, storage, fold_type):
        super().__init__(brand, model, storage)
        self.fold_type = fold_type

    # Override special_feature
    def special_feature(self):
        print(f"{self.brand} {self.model} folds in a {self.fold_type} style 🤯")


# Polymorphism in action
phones = [
    GamingPhone("Asus", "ROG Phone 7", "512GB", "Liquid Cooling"),
    CameraPhone("Samsung", "Galaxy S23 Ultra", "256GB", 200),
    FoldablePhone("Samsung", "Galaxy Z Fold 5", "512GB", "book-like")
]

for phone in phones:
    phone.make_call("123-456-789")
    phone.special_feature()
    print("-" * 50)
