from collections import UserDict
from datetime import datetime

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    def __init__(self, name):
        super().__init__(name)


class Phone(Field):
    def __init__(self, phone):
        self.value = phone 

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        if not new_value.isdigit() or len(new_value) != 10:
            raise ValueError("Phone number must contain exactly 10 digits.")
        self._value = new_value

    def __str__(self):
        return self._value


class Record:
    def __init__(self, name : str):
        self.name = Name(name)
        self.phones : list[Phone] = []
        self.birthday : Birthday = None
        
    def add_phone(self, phone):
        try:
            self.phones.append(Phone(phone))
            return "Phone added"
        except ValueError as e:
            return f"Invalid phone: {e}"
    
    def remove(self, phone):
        for p in self.phones:
            if p.value == phone:
                self.phones.remove(p)
                return f"Phone {phone} deleted"
        return f"Phone {phone} not found"
    
    def edit_phone(self,old_phone, new_phone):
        for p in self.phones:
            if p.value == old_phone:
                p.value = new_phone
                return f'Old phone : {old_phone} was changed on {new_phone}'
        return 'Phone not found'
    
    def find_phone(self, phone):
        for p in self.phones:
            if p.value == phone:
                return p
        return None
    
    def add_birthday(self,birthday:str):
        try:
            self.birthday = Birthday(birthday)
            return "Birthday added"
        except ValueError as er:
            return f"Invalid birthdat {er}"
    
    def __str__(self):
        phones = '; '.join(phone.value for phone in self.phones) if self.phones else "No phones yet"
        birthday = f', birthday: {self.birthday}' if self.birthday else ""
        return f"Contact name: {self.name.value}, phones: {phones}{birthday}"
    
    
class Birthday(Field):
    def __init__(self, value:str):
        try:
            birthday_date = datetime.strptime(value, "%d.%m.%Y").date()
            super().__init__(birthday_date)
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")
    def __str__(self):
        return self.value.strftime("%d.%m.%Y")

class AddressBook(UserDict): 
    def add_record(self, record):
        self.data[record.name.value] = record
        return
    
    def find(self, name):
        return self.data.get(name)
    
    def delete(self, name):
        if name in self.data:
            del self.data[name]
            return f"Record {name} deleted"
        return f"{name} not found"
    def get_upcomming_birthdays(self):
        today = date.today()
        next_week = today + timedelta(days=7)
        upcoming = []

        for record in self.data.values():
            if record.birthday:
                birthday_this_year = record.birthday.value.replace(year = today.year)

            if birthday_this_year < today:
                birthday_this_year = birthday_this_year.replace(year=today.year+1)
                
            if today <= birthday_this_year <= next_week:
                upcoming.append({
                    "name": record.name.value,
                    "birthday": birthday_this_year.strftime("%d.%m.%Y")
                })
        return upcoming
    



# Створення нової адресної книги
book = AddressBook()

# Створення запису для John
john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")
john_record.add_birthday("25.12.1990")

# Додавання запису John до адресної книги
book.add_record(john_record)

# Створення та додавання нового запису для Jane
jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)

# Виведення всіх записів у книзі
for name, record in book.data.items():
    print(record)
# Знаходження та редагування телефону для John
john = book.find("John")
john.edit_phone("1234567890", "1112223333")

print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

# Пошук конкретного телефону у записі John
found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone} : {john.birthday}")  # Виведення: 5555555555

# Видалення запису Jane
book.delete("Jane")
