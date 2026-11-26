class Bird:
    def fly(self):
        print("Flying bird")

class Sparrow(Bird):
    def fly(self):
        print("Sparrow flying")

class Penguin(Bird):
    def fly(self):
        # raise NotImplementedError("Penguins can't fly")
        raise Exception("Penguins can't fly")  # This violates Liskov Substitution Principle

def make_bird_fly(bird: Bird):
    bird.fly()

make_bird_fly(Sparrow())  # Works fine
make_bird_fly(Penguin())  # Raises an exception, violating Liskov Substitution Principle

