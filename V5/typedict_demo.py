from typing import TypedDict

class User(TypedDict):
    id: int
    name: str
    email: str
    age:int

userinfo=User(id=1, name="Rohit Kumar", email="r120dhiman@gmail.com", age="25")
print(userinfo)