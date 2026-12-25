#models.py
class Expense:
    def __init__(self,category,price,note):
        self.category = category
        self.price = price
        self.note = note
        
    def describe(self):
        return f"{self.category} | {self.price} | {self.note}"
    
    def to_dict(self):
        return {"category": self.category, "price": self.price, "note": self.note}
    
    @classmethod
    def from_dict(cls,data):
        return cls(data["category"] , data["price"], data["note"])
    
class Contacts:
    def __init__(self, name, phno, email):
        self.name = name.strip().title()
        self.phno = phno
        self.email = email
    def describe(self):
        return f"{self.name} | {self.phno} | {self.email}"
    def to_dict(self):
        return {"name": self.name, "phno": self.phno, "email": self.email}
    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["phno"], data["email"])
        
        