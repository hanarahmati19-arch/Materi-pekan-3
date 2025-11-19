from abc import ABC, abstractmethod

# ===========================
# 1. ABSTRACT CLASS (Abstraction)
# ===========================
class JapaneseFood(ABC):
    # Class variable
    category = "Makanan Jepang"

    def __init__(self, name, price):
        # Instance variable + Encapsulation
        self._name = name          # protected
        self.__price = price       # private

    @abstractmethod
    def serve(self):
        """Cara penyajian, harus di-override oleh subclass"""
        pass

    # Getter & Setter (Encapsulation)
    def get_price(self):
        return self.__price

    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Harga tidak valid!")

    # Instance method
    def info(self):
        return f"{self._name} - Rp{self.__price}"

    # Class method
    @classmethod
    def show_category(cls):
        return f"Kategori: {cls.category}"

    # Static method
    @staticmethod
    def greeting():
        return "Selamat datang di menu makanan Jepang!"


# ===========================
# 2. INHERITANCE + POLYMORPHISM
# ===========================
class Sushi(JapaneseFood):
    def serve(self):
        return "Disajikan dengan wasabi dan kecap asin."


class Ramen(JapaneseFood):
    def serve(self):
        return "Disajikan panas dalam mangkuk dengan kaldu."


class Tempura(JapaneseFood):
    def serve(self):
        return "Disajikan renyah dengan saus tentsuyu."


# ===========================
# 3. MAIN PROGRAM
# ===========================
def main():
    # Local variable
    restaurant_name = "Sakura Japanese Diner"

    print("=== Japanese Food System ===")
    print(f"Restoran: {restaurant_name}")
    print(JapaneseFood.greeting())
    print(JapaneseFood.show_category())
    print("\nDaftar Menu:\n")

    # Membuat objek makanan
    sushi = Sushi("Sushi Salmon", 35000)
    ramen = Ramen("Ramen Shoyu", 45000)
    tempura = Tempura("Ebi Tempura", 30000)

    # List menu
    menu = [sushi, ramen, tempura]

    # Tampilkan semua menu
    for item in menu:
        print(item.info())
        print("Penyajian:", item.serve())
        print("-")

    # Uji encapsulation
    print("\n=== Uji Encapsulation ===")
    print("Harga awal Ramen:", ramen.get_price())
    ramen.set_price(50000)
    print("Harga setelah diubah:", ramen.get_price())


# Jalankan program
main()
