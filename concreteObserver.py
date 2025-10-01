from observer import Observer

class ConcreteObserver(Observer):
    def __init__(self, name):
        self.name = name

    def update(self, subject):
        print(f"{self.name} received update from {subject.name}: {subject.state}")