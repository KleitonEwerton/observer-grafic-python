from subject import Subject

class ConcreteSubject(Subject):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self._state = None

    @property
    def state(self):
        return self._state

    @state.setter
    def state(self, value):
        self._state = value
        self.notify()