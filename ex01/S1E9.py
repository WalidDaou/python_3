from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract base class representing a Game of Thrones character."""

    @abstractmethod
    def __init__(self, first_name, is_alive=True):
        """Initialize a character with a first name and alive status."""
        self.first_name = first_name
        self.is_alive = is_alive

    def die(self):
        """Mark the character as dead."""
        self.is_alive = False


class Stark(Character):
    """Class representing the Stark family."""

    def __init__(self, first_name, is_alive=True):
        """Initialize a Stark character."""
        super().__init__(first_name, is_alive)

        

def main():
    """Test the Character and Stark classes."""


if __name__ == "__main__":
    main()
