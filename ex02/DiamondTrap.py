from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """Class representing a king who is both Baratheon and Lannister."""

    def __init__(self, first_name, is_alive=True):
        """Initialize a King character."""
        super().__init__(first_name, is_alive)

    @property
    def eyes(self):
        """Return the color of the eyes."""
        return self.__dict__["eyes"]

    @eyes.setter
    def eyes(self, color):
        """Set the color of the eyes."""
        self.__dict__["eyes"] = color

    @property
    def hairs(self):
        """Return the color of the hairs."""
        return self.__dict__["hairs"]

    @hairs.setter
    def hairs(self, color):
        """Set the color of the hairs."""
        self.__dict__["hairs"] = color

    def get_eyes(self):
        """Return the eye color."""
        return self.eyes

    def set_eyes(self, color):
        """Set the eye color."""
        self.eyes = color

    def get_hairs(self):
        """Return the hair color."""
        return self.hairs

    def set_hairs(self, color):
        """Set the hair color."""
        self.hairs = color


def main():
    """Run a minimal example."""


if __name__ == "__main__":
    main()
