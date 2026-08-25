
# Chie Chie's Fries: Prep time modified to 3 minutes during lunch rush.

#Chi Chies fries take approximately 2mins to cook.
#The average was calculated based on real life data


#All drink flavours will be available.

# Drinks usually available: Coke, Sprite,brothers, sting,fruita and Water choices are available.

#Student and vendor entities:
class Student:
    def __init__(self, phone_number: str, name: str, programme: str, email: str | None, campus_residence: str, trust_score: int = 100) -> None:
        self._phone_number = phone_number
        self.name = name
        self.programme = programme
        self.email = email
        self.campus_residence = campus_residence
        self.trust_score = trust_score
        
    @property
    def phone_number(self) -> str:
        return self._phone_number

    def deduct_trust_points(self, points: int) -> None:
        if points < 0:
            raise ValueError("Points to deduct must be a positive integer.")
        self.trust_score = max(0, self.trust_score - points)

    def increase_trust_points(self, points: int) -> None:
        if points < 0:
            raise ValueError("Points to increase must be a positive integer.")
        self.trust_score += points

        if self.trust_score > 100:
            self.trust_score = 100

#Testing Student class
if __name__ == "__main__":

    taku: Student = Student(phone_number="+2637123456790", name="Taku", programme="Computer Science", email="taku@gmail.com", campus_residence="On Campus")
    sean: Student = Student(phone_number="+263712344790", name="Sean", programme="Telecoms", email="sean@gmail.com", campus_residence="Off Campus")

    taku.deduct_trust_points(50)
    print(f"Taku's trust score after deduction: {taku.trust_score}")  # Expected: 50

    sean.deduct_trust_points(120)
    print(f"Sean's trust score after deduction: {sean.trust_score}")  # Expected: 0

    kade: Student = Student(phone_number="+263712345091", name="Kade", programme="Engineering", email="kade@gmail.com", campus_residence="On Campus")
    kade.deduct_trust_points(10)
    print(f"Kade's trust score: {kade.trust_score}")  # Expected: 90  
    kade.increase_trust_points(20)
    print(f"Kade's new trust score: {kade.trust_score}")

    brendon: Student = Student(phone_number="+263712345001", name="Brendon", programme="Biomed", email="brendon@gmail.com", campus_residence="Off Campus")
    brendon.deduct_trust_points(2)
    print(f"Brendon's new trust score is: {brendon.trust_score}")
    brendon.increase_trust_points(5)
    print(f"Brendon's new trust score is: {brendon.trust_score}")

    aj: Student = Student(phone_number="+263711145001", name="aj", programme="IME", email="aj@gmail.com", campus_residence="Off Campus")

    try:
         aj.deduct_trust_points(-10)

    except ValueError as e:
         print(f"{e} Please ensure that the point entered is correct")

     


