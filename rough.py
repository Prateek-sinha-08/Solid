from abc import ABC, abstractmethod
class Test(ABC):
    @abstractmethod
    def test(self):
        pass
    @abstractmethod
    def test2(self):
        pass

class Child1(ABC):
    def test(self):
        print("test")

    # def test2(self):
    #     print("test2")

class Child2(ABC):
    def test2(self):
        print("test2")

c = Child1()
c.test()  # Output: test