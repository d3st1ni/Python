class Ticket:
    total = 0

    def __init__(self, name):
        self.name = name
        Ticket.total += 1

    @classmethod
    def from_text(cls, text):
        return cls(text.strip())

    @staticmethod
    def valid_name(text):
        return text.strip() != ""


print(Ticket.total)  # 0

t1 = Ticket.from_text(" Mia ")
t2 = Ticket("Alex")

print(f"[{t1.name}]")  # [Mia] -> no spaces left
print(t2.name)         # Alex
print(Ticket.total)    # 2

print(Ticket.valid_name(" Bob "))  # True
print(Ticket.valid_name("   "))    # False
print(Ticket.valid_name(""))       # False

text = "   "
if Ticket.valid_name(text):
    Ticket.from_text(text)
else:
    print("Invalid name")  # Invalid name
print(Ticket.total)        # 2 -> no ticket was created
