class Person:
    """
    Parent class for all people in the system.
    """

    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name