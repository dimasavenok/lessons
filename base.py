
class User:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def helloy(self):
        return f"{self.name} say"

    def __str__(self):
        return "gggg"


user = User(name="dima", age=20)

print(user)
print(user.name)
print(user.helloy())


# user = {
#     "name": "dima",
#     "age": 20
# }
# user["aug"] = 3
# print(user)
# print(user["name"])