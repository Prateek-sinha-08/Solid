# Solid
This is a series for leaning all the princple of SOLID starting from S to D. With proper code logic and a decent project

1. S -> Make a new class or a class should have only one reason to change and shouldn't perform other task apart from it's
scope means : low coupling (dependy on other) and high cohesion(how tightly the pieces inside the single module work for one purpose)

2. O -> Open for extension closed for modification. It means, a main class shouldn't be changed if a new functions/method is needed to be added. as we can cleraly see in the example of OCP folder.

3. L -> ( Liskov substitution ) -> It says that if a class B is a child of A, then object of class A should be replacable with obj of class B without breaking the program.

#substitution means in LSP -> The ability to replace one implementation with another is substitution. (it's more about behavioural substitutability than same name).

Suppose we have a function:
def process_payment(payment_method):    payment_method.pay(1000)


The function does not care whether the object is:
CreditCard
UPI
PayPal
BankTransfer

It only knows:
“I was given something that behaves like a valid PaymentMethod.”

So this should work:
payment = CreditCard(...)process_payment(payment)


and this too:
payment = UPI(...)process_payment(payment)

**The formal idea behind LSP is commonly expressed as: if some property is true for objects of type T, it should remain true for objects of a subtype S**

*The formal idea behind LSP is commonly expressed as: if some property is true for objects of type T, it should remain true for objects of a subtype S*

The design incorrectly assumed:
Every Bird can fly

But that is false.

A better model is:
class Bird:    
    def eat(self):        
    ...
class FlyingBird(Bird):    
    def fly(self):        
    ...
class Sparrow(FlyingBird):    
pass
class Eagle(FlyingBird):    
pass
class Penguin(Bird):    
pass


Now:
                Bird
               /    \
              /      \
     FlyingBird      Penguin
        /    \
   Sparrow   Eagle


4. I -> Interface segregation Principle -> it says if a sub-class doesn't used the absmethod then you need to create a new interface(contract). ALso LSP and ISP works together means, if an interface is saying an Employee (ABC) can eat (absmethod) but Robot(Employee) raises notimplemented error then it's a voilation of LSP that's why LSP and ISP works together. In such case, creates three new Interface ([Workable, Sleepable, Eatable]).


5. D -> Dependency INversion Principle 
https://app.notion.com/p/SOLID-Principle-3bb84bb38c7b80548388e58ba5fe1331?p=3be84bb38c7b80c29c96d5ae10070432&pm=s
