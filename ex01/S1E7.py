from S1E9 import Character


class Baratheon(Character):
    """Representing the Baratheon family."""

    def __init__(self, first_name, is_alive=True):
        """Initialize a Baratheon character."""
        super().__init__(first_name, is_alive)
        self.family_name = "Baratheon"
        self.eyes = "brown"
        self.hairs = "dark"

    def __str__(self):
        """Return the string representation of a Baratheon."""
        return f"Vector: ('{self.family_name}', '{self.eyes}', " \
               f"'{self.hairs}')"

    def __repr__(self):
        """Return the official representation of a Baratheon."""
        return f"Vector: ('{self.family_name}', '{self.eyes}', " \
               f"'{self.hairs}')"


class Lannister(Character):
    """Representing the Lannister family."""

    def __init__(self, first_name, is_alive=True):
        """Initialize a Lannister character."""
        super().__init__(first_name, is_alive)
        self.family_name = "Lannister"
        self.eyes = "blue"
        self.hairs = "light"

    def __str__(self):
        """Return the string representation of a Lannister."""
        return f"Vector: ('{self.family_name}', '{self.eyes}', " \
               f"'{self.hairs}')"

    def __repr__(self):
        """Return the official representation of a Lannister."""
        return f"Vector: ('{self.family_name}', '{self.eyes}', " \
               f"'{self.hairs}')"

    @classmethod
    def create_lannister(cls, first_name, is_alive=True):
        """Create a Lannister character."""
        return cls(first_name, is_alive)


def main():
    """Run a minimal example."""


if __name__ == "__main__":
    main()
