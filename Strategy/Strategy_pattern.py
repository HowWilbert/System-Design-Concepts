""" 
Strategy Pattern Implementation in Python

Goal - Implement the Strategy design pattern, for Ducks.

Plan - 
1. Client : Duck 
2. Behavioural Interface : IFlyBehaviour, IQuackBehaviour
3. Concrete Behavioural Classes : jetFlying, noFlying
"""

class Duck:
    '''
    this is the main Client, 
    Duck Has IflyBehaviour, IQuackBehaviour, IrunBehaviour
    '''
    def __init__(self, fly_behaviour, display_behaviour, run_behaviour):
        self.fly_behaviour = fly_behaviour
        self.display_behaviour = display_behaviour
        self.run_behaviour = run_behaviour

    def perform_fly(self):
        self.fly_behaviour.fly()

    def perform_display(self):
        self.display_behaviour.display()

    def perform_run(self):
        self.run_behaviour.run()

class IFlyBehaviour:
    ''' 
    This is an Interface class for Flying.
    '''
    def fly(self):
        pass

class IdisplayBehaviour:
    '''
    This is an Interface class for Quacking. 
    '''
    def display(self):
        pass

class IRunBehaviour:
    '''
    This is an Interface class for Running.
    '''
    def run(self):
        pass

class JetFlying(IFlyBehaviour):
    '''
    This is a Concrete class for JetFlying.
    '''
    def fly(self):
        print("I am flying with Jet Engine")

class NoFlying(IFlyBehaviour):
    '''
    This is a Concrete class for NoFlying.
    '''
    def fly(self):
        print("I can't fly")

class textDisplay(IdisplayBehaviour):
    '''
    This is a Concrete class for text display.
    '''
    def display(self):
        print("text Display")

class graphicDisplay(IdisplayBehaviour):
    '''
    This is a concrete class for Graphic Display
    '''
    def display(self):
        print("graphic Display")

class slowRunning(IRunBehaviour):
    '''
    This is a Concrete class for SlowRunning. 
    '''
    def run(self):
        print("I am running slowly!")

class fastRunning(IRunBehaviour):
    '''
    This is a concrete class for Fast Running.
    '''
    def run(self):
        print("I am running Fast!")

class noRunning(IRunBehaviour):
    '''
    This is a concrete class for no Running.
    '''
    def run(self):
        print("I never run")


MountainDuck = Duck(
    fly_behaviour=JetFlying(),
    display_behaviour=textDisplay(),
    run_behaviour=slowRunning()
)

MountainDuck.run_behaviour.run()
MountainDuck.display_behaviour.display()
MountainDuck.fly_behaviour.fly()