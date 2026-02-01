# ================================
# Community Equipment Lending System (CELS)
# main.py
# ================================

import json
from abc import ABC, abstractmethod

# =========================================
# ABSTRACT CLASS (ABSTRACTION)
# =========================================
class Person(ABC):
    def __init__(self, name, contact):
        self._name = name          # Encapsulation
        self._contact = contact

    @abstractmethod
    def get_details(self):
        pass


# =========================================
# INHERITANCE + POLYMORPHISM
# =========================================
class Member(Person):
    def __init__(self, member_id, name, contact):
        super().__init__(name, contact)
        self._member_id = member_id

    # Polymorphism: same method name, different implementation
    def get_details(self):
        return f"ID: {self._member_id}, Name: {self._name}, Contact: {self._contact}"

    def to_dict(self):
        return {
            "member_id": self._member_id,
            "name": self._name,
            "contact": self._contact
        }


# =========================================
# EQUIPMENT CLASS
# =========================================
class Equipment:
    def __init__(self, equipment_id, name):
        self._equipment_id = equipment_id
        self._name = name
        self._is_available = True  # Encapsulation

    def mark_borrowed(self):
        self._is_available = False

    def mark_returned(self):
        self._is_available = True

    def to_dict(self):
        return {
            "equipment_id": self._equipment_id,
            "name": self._name,
            "is_available": self._is_available
        }


# =========================================
# LOAN CLASS
# =========================================
class Loan:
    def __init__(self, member_id, equipment_id):
        self.member_id = member_id
        self.equipment_id = equipment_id

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "equipment_id": self.equipment_id
        }


# =========================================
# DATA MANAGER (FILE HANDLING)
# =========================================
class DataManager:
    @staticmethod
    def save(filename, data):
        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

    @staticmethod
    def load(filename):
        try:
            with open(filename, "r") as file:
                return json.load(file)
        except FileNotFoundError:
            return []


# =========================================
# MENU SYSTEM
# =========================================
class MenuSystem:
    def __init__(self):
        self.members = []
        self.equipment = []
        self.loans = []

        self.load_data()

    # ---------------------------
    # DATA LOADING
    # ---------------------------
    def load_data(self):
        for m in DataManager.load("members.json"):
            self.members.append(Member(m["member_id"], m["name"], m["contact"]))

        for e in DataManager.load("equipment.json"):
            eq = Equipment(e["equipment_id"], e["name"])
            eq._is_available = e["is_available"]
            self.equipment.append(eq)

        for l in DataManager.load("loans.json"):
            self.loans.append(Loan(l["member_id"], l["equipment_id"]))

    def save_data(self):
        DataManager.save("members.json", [m.to_dict() for m in self.members])
        DataManager.save("equipment.json", [e.to_dict() for e in self.equipment])
        DataManager.save("loans.json", [l.to_dict() for l in self.loans])

    # ---------------------------
    # MENU OPTIONS
    # ---------------------------
    def add_member(self):
        member_id = input("Enter member ID: ")
        name = input("Enter name: ")
        contact = input("Enter contact: ")
        self.members.append(Member(member_id, name, contact))
        self.save_data()
        print("Member added successfully.")

    def add_equipment(self):
        equipment_id = input("Enter equipment ID: ")
        name = input("Enter equipment name: ")
        self.equipment.append(Equipment(equipment_id, name))
        self.save_data()
        print("Equipment added successfully.")

    def view_members(self):
        if not self.members:
            print("No members found.")
        for m in self.members:
            print(m.get_details())

    def view_equipment(self):
        for e in self.equipment:
            status = "Available" if e._is_available else "Borrowed"
            print(f"ID: {e._equipment_id}, Name: {e._name}, Status: {status}")

    def lend_equipment(self):
        member_id = input("Enter member ID: ")
        equipment_id = input("Enter equipment ID: ")

        for e in self.equipment:
            if e._equipment_id == equipment_id and e._is_available:
                e.mark_borrowed()
                self.loans.append(Loan(member_id, equipment_id))
                self.save_data()
                print("Equipment successfully lent.")
                return

        print("Equipment not available.")

    def return_equipment(self):
        equipment_id = input("Enter equipment ID to return: ")

        for loan in self.loans:
            if loan.equipment_id == equipment_id:
                self.loans.remove(loan)
                for e in self.equipment:
                    if e._equipment_id == equipment_id:
                        e.mark_returned()
                self.save_data()
                print("Equipment returned successfully.")
                return

        print("Loan record not found.")

    # ---------------------------
    # MAIN MENU
    # ---------------------------
    def run(self):
        while True:
            print("\n--- Community Equipment Lending System ---")
            print("1. Add Member")
            print("2. Add Equipment")
            print("3. View Members")
            print("4. View Equipment")
            print("5. Lend Equipment")
            print("6. Return Equipment")
            print("7. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                self.add_member()
            elif choice == "2":
                self.add_equipment()
            elif choice == "3":
                self.view_members()
            elif choice == "4":
                self.view_equipment()
            elif choice == "5":
                self.lend_equipment()
            elif choice == "6":
                self.return_equipment()
            elif choice == "7":
                print("Goodbye!")
                break
            else:
                print("Invalid option.")


# =========================================
# PROGRAM ENTRY POINT
# =========================================
if __name__ == "__main__":
    menu = MenuSystem()
    menu.run()
