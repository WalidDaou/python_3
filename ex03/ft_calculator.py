class calculator:
    """Class performing scalar operations on a vector."""

    def __init__(self, vector):
        """Initialize the calculator with a vector."""
        self.vector = vector

    def __add__(self, object) -> None:
        """Add a scalar to each element of the vector."""
        for i in range(len(self.vector)):
            self.vector[i] += object
        print(self.vector)

    def __mul__(self, object) -> None:
        """Multiply each element of the vector by a scalar."""
        for i in range(len(self.vector)):
            self.vector[i] *= object
        print(self.vector)

    def __sub__(self, object) -> None:
        """Subtract a scalar from each element of the vector."""
        for i in range(len(self.vector)):
            self.vector[i] -= object
        print(self.vector)

    def __truediv__(self, object) -> None:
        """Divide each element of the vector by a scalar."""
        if object == 0:
            print("Error: division by zero")
            return None
        for i in range(len(self.vector)):
            self.vector[i] /= object
        print(self.vector)


def main():
    """Run a minimal example."""


if __name__ == "__main__":
    main()
