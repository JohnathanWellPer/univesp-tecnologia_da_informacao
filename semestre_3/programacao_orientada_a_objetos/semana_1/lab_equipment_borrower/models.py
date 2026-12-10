"""Object-oriented domain models for lab equipment loans (COM230 Semana 1)."""

from __future__ import annotations

VALID_CONDITIONS: tuple[str, ...] = ("ok", "maintenance", "damaged")


class Equipment:
    """Represents a trackable technical equipment asset with encapsulated state."""

    def __init__(
        self,
        asset_code: str,
        name: str,
        category: str,
        condition: str = "ok",
    ) -> None:
        clean_code = asset_code.strip()
        clean_name = name.strip()
        clean_category = category.strip()
        if not clean_code:
            raise ValueError("asset_code cannot be empty.")
        if not clean_name:
            raise ValueError("name cannot be empty.")
        if not clean_category:
            raise ValueError("category cannot be empty.")

        self._asset_code = clean_code
        self._name = clean_name
        self._category = clean_category
        self._condition = "ok"
        self.condition = condition
        self._available = True
        self._borrower: str | None = None

    @property
    def asset_code(self) -> str:
        """Return the immutable asset identifier."""
        return self._asset_code

    @property
    def name(self) -> str:
        """Return the equipment name."""
        return self._name

    @property
    def category(self) -> str:
        """Return the equipment category."""
        return self._category

    @property
    def condition(self) -> str:
        """Return the current operational condition."""
        return self._condition

    @condition.setter
    def condition(self, value: str) -> None:
        """Validate and update the equipment condition."""
        normalized = value.strip().lower()
        if normalized not in VALID_CONDITIONS:
            raise ValueError(
                f"Invalid condition '{value}'. Expected one of: {', '.join(VALID_CONDITIONS)}."
            )
        self._condition = normalized

    @property
    def available(self) -> bool:
        """Return True when the equipment is available for checkout."""
        return self._available

    @property
    def borrower(self) -> str | None:
        """Return the current borrower name, or None when available."""
        return self._borrower

    def checkout(self, borrower: str) -> None:
        """Loan this equipment to a borrower if available and in 'ok' condition."""
        clean_borrower = borrower.strip()
        if not clean_borrower:
            raise ValueError("borrower cannot be empty.")
        if not self._available:
            raise ValueError(
                f"Equipment '{self._asset_code}' is already borrowed by {self._borrower}."
            )
        if self._condition != "ok":
            raise ValueError(
                f"Equipment '{self._asset_code}' cannot be borrowed while condition is '{self._condition}'."
            )
        self._available = False
        self._borrower = clean_borrower

    def return_item(self, new_condition: str | None = None) -> None:
        """Return this equipment to inventory and optionally update its condition."""
        if self._available:
            raise ValueError(f"Equipment '{self._asset_code}' is not currently borrowed.")
        if new_condition is not None:
            self.condition = new_condition
        self._available = True
        self._borrower = None

    def summary(self) -> str:
        """Return a human-readable single-line status summary."""
        status = "available" if self._available else f"borrowed by {self._borrower}"
        return f"[{self._asset_code}] {self._name} ({self._category}) | condition={self._condition} | {status}"


class LoanRegistry:
    """Encapsulates a collection of Equipment assets and loan operations."""

    def __init__(self) -> None:
        self._items: dict[str, Equipment] = {}

    def register(self, equipment: Equipment) -> None:
        """Register a new Equipment instance, rejecting duplicate asset codes."""
        if equipment.asset_code in self._items:
            raise ValueError(f"Asset code '{equipment.asset_code}' is already registered.")
        self._items[equipment.asset_code] = equipment

    def get(self, asset_code: str) -> Equipment:
        """Fetch an Equipment by asset code or raise KeyError."""
        clean_code = asset_code.strip()
        if clean_code not in self._items:
            raise KeyError(f"Equipment '{clean_code}' not found.")
        return self._items[clean_code]

    def borrow(self, asset_code: str, borrower: str) -> Equipment:
        """Check out a registered equipment item to a borrower."""
        item = self.get(asset_code)
        item.checkout(borrower)
        return item

    def return_equipment(
        self, asset_code: str, new_condition: str | None = None
    ) -> Equipment:
        """Return a borrowed equipment item and optionally update condition."""
        item = self.get(asset_code)
        item.return_item(new_condition=new_condition)
        return item

    def list_available(self) -> list[Equipment]:
        """Return all currently available equipment items."""
        return [item for item in self._items.values() if item.available]

    def list_borrowed(self) -> list[Equipment]:
        """Return all currently borrowed equipment items."""
        return [item for item in self._items.values() if not item.available]

    def list_all(self) -> list[Equipment]:
        """Return all registered equipment items."""
        return list(self._items.values())
