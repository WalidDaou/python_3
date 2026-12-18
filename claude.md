Implement the 42 project "Training Piscine Python for datascience - 3: Oriented Object Programming" (Version 1.00) strictly following the 42 Python norm and the exact project scope—no extra files, features, abstractions, or unrequested error handling.

## Scope & Directory Structure
Create ONLY these 8 files (do not add READMEs, configs, extra modules, or leave test scripts or `__pycache__` behind):
- ex00/S1E9.py
- ex01/S1E9.py
- ex01/S1E7.py
- ex02/S1E9.py
- ex02/S1E7.py
- ex02/DiamondTrap.py
- ex03/ft_calculator.py
- ex04/ft_calculator.py

Keep `S1E9.py` copied into `ex01/` and `ex02/`, and `S1E7.py` copied into `ex02/`, so relative module imports work directly from inside each exercise directory.

## Strict Norm & Coding Rules
- Target Python 3.10.
- Allowed functions: None (only standard-library `abc` where required in `S1E9.py`; no third-party libraries).
- Explicit imports only (never `from module import *`).
- No global variables and no executable code in the global scope.
- Include an empty/minimal `def main():` guarded by `if __name__ == "__main__":` in each file so importing has no side effects and running directly executes no stray top-level code.
- Every class, method (including `__init__`, dunder methods, getters/setters, and `main`), and function must have a docstring.
- No uncaught exceptions (handle only the error case explicitly requested in ex03).
- Code must pass `flake8` with zero errors/warnings (max 79 chars per line, PEP 8 spacing and blank lines, no unused imports/variables, trailing newline).

## Exercise Specifications

### ex00/S1E9.py — GOT S1E9
- Import `ABC, abstractmethod` from `abc`.
- Create abstract class `Character(ABC)`:
  - Mark `__init__(self, first_name, is_alive=True)` with `@abstractmethod` and assign `self.first_name = first_name` and `self.is_alive = is_alive`.
  - Add concrete method `die(self)` that sets `self.is_alive = False`.
- Create class `Stark(Character)`:
  - Implement `__init__(self, first_name, is_alive=True)` calling `super().__init__(first_name, is_alive)`.
  - Inherit `die(self)` (ensure `Stark`, `Stark.__init__`, and `Stark.die` all expose docstrings).
- Expected behavior:
  - `Character("hodor")` must raise `TypeError` (cannot instantiate abstract class).
  - `Stark("Ned").__dict__` -> `{'first_name': 'Ned', 'is_alive': True}`
  - After `.die()`, `is_alive` is `False`.
  - `Stark("Lyanna", False).__dict__` -> `{'first_name': 'Lyanna', 'is_alive': False}`

### ex01/S1E7.py (+ copy of ex00/S1E9.py) — GOT S1E7
- Import `Character` from `S1E9`.
- Create `Baratheon(Character)` (docstring: `"Representing the Baratheon family."`):
  - `__init__(self, first_name, is_alive=True)` calling `super().__init__(first_name, is_alive)`, then setting `self.family_name = "Baratheon"`, `self.eyes = "brown"`, `self.hairs = "dark"`.
- Create `Lannister(Character)` (docstring: `"Representing the Lannister family."`):
  - `__init__(self, first_name, is_alive=True)` calling `super().__init__(first_name, is_alive)`, then setting `self.family_name = "Lannister"`, `self.eyes = "blue"`, `self.hairs = "light"`.
  - Add `@classmethod def create_lannister(cls, first_name, is_alive=True):` returning `cls(first_name, is_alive)`.
- On both classes, implement `__str__` and `__repr__` returning:
  `f"Vector: ('{self.family_name}', '{self.eyes}', '{self.hairs}')"`
  so `print(obj.__str__)` and `print(obj.__repr__)` display:
  `<bound method Baratheon.__str__ of Vector: ('Baratheon', 'brown', 'dark')>` (and matching output for `Lannister` and `__repr__`).

### ex02/DiamondTrap.py (+ copies of S1E9.py and S1E7.py) — Now it's weird!
- Import `Baratheon, Lannister` from `S1E7`.
- Create `King(Baratheon, Lannister)`:
  - `__init__(self, first_name, is_alive=True)` calling `super().__init__(first_name, is_alive)` (C3 MRO gives Baratheon defaults).
  - Use `@property` and setter for `eyes` and `hairs`, reading/writing directly via `self.__dict__["eyes"]` and `self.__dict__["hairs"]` so `Joffrey.__dict__` keeps the exact keys `'eyes'` and `'hairs'` (no `_eyes`/`_hairs` keys and no recursion).
  - Provide methods `get_eyes(self)`, `set_eyes(self, color)`, `get_hairs(self)`, and `set_hairs(self, color)` that read/assign through the `self.eyes` and `self.hairs` properties.
- Expected behavior:
  - `Joffrey = King("Joffrey")` -> `Joffrey.__dict__` is `{'first_name': 'Joffrey', 'is_alive': True, 'family_name': 'Baratheon', 'eyes': 'brown', 'hairs': 'dark'}`.
  - After `Joffrey.set_eyes("blue")` and `Joffrey.set_hairs("light")`:
    - `Joffrey.get_eyes()` -> `blue`
    - `Joffrey.get_hairs()` -> `light`
    - `Joffrey.__dict__` -> `{'first_name': 'Joffrey', 'is_alive': True, 'family_name': 'Baratheon', 'eyes': 'blue', 'hairs': 'light'}`.

### ex03/ft_calculator.py — Calculate my vector
- Create class `calculator` (exact lowercase name) accepting a vector in `__init__(self, vector)` and storing `self.vector = vector`.
- Implement `__add__(self, object) -> None`, `__mul__(self, object) -> None`, `__sub__(self, object) -> None`, and `__truediv__(self, object) -> None`:
  - Each operation mutates `self.vector` in-place element-by-element with the scalar and prints `self.vector`.
  - Add error handling ONLY for division by zero in `__truediv__`: if `object == 0`, print an error message without raising an exception or modifying `self.vector`, and return `None`.
- Verify in-place behavior matches:
  - `calculator([0.0, 1.0, 2.0, 3.0, 4.0, 5.0]) + 5` -> `[5.0, 6.0, 7.0, 8.0, 9.0, 10.0]`
  - `calculator([0.0, 1.0, 2.0, 3.0, 4.0, 5.0]) * 5` -> `[0.0, 5.0, 10.0, 15.0, 20.0, 25.0]`
  - `v3 = calculator([10.0, 15.0, 20.0]); v3 - 5; v3 / 5` -> `[5.0, 10.0, 15.0]` then `[1.0, 2.0, 3.0]`

### ex04/ft_calculator.py — Calculate my dot product
- Create class `calculator` (exact lowercase name, standalone—do NOT include ex03 logic).
- Add no error handling.
- Implement three `@staticmethod` methods (usable without instantiation) matching exact names and signatures:
  - `dotproduct(V1: list[float], V2: list[float]) -> None` -> prints `f"Dot product is: {result}"`
  - `add_vec(V1: list[float], V2: list[float]) -> None` -> prints `f"Add Vector is: {result}"` (convert elements to `float`)
  - `sous_vec(V1: list[float], V2: list[float]) -> None` -> prints `f"Sous Vector is: {result}"` (convert elements to `float`)
- For `a = [5, 10, 2]` and `b = [2, 4, 3]`:
  - `Dot product is: 56`
  - `Add Vector is: [7.0, 14.0, 5.0]`
  - `Sous Vector is: [3.0, 6.0, -1.0]`

## Verification & Cleanup
1. Test all 5 exercises using temporary inline `python3 -c` commands run from inside each `ex0x/` directory (including `Character("hodor")` raising `TypeError` in ex00 and division by zero in ex03).
2. Run `flake8` on all 8 files and fix any warnings/errors.
3. Delete any `__pycache__/` folders created during testing so only the 8 required `.py` files remain.
