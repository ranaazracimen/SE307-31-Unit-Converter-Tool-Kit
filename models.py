"""Data model for storing a single conversion record."""
from datetime import datetime


class ConversionRecord:
    """Represents one completed unit conversion."""

    def __init__(
        self,
        category: str,
        value: float,
        from_unit: str,
        to_unit: str,
        result: float,
        timestamp: str | None = None,
    ) -> None:
        self.category = category
        self.value = value
        self.from_unit = from_unit
        self.to_unit = to_unit
        self.result = result
        self.timestamp = timestamp or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self) -> dict:
        """Convert the record to a dictionary for JSON storage."""
        return {
            "category": self.category,
            "value": self.value,
            "from_unit": self.from_unit,
            "to_unit": self.to_unit,
            "result": round(self.result, 4),
            "timestamp": self.timestamp,
        }

    def __str__(self) -> str:
        return (
            f"[{self.timestamp}] {self.category.title():<11} | "
            f"{self.value:,.2f} {self.from_unit} -> {self.result:,.2f} {self.to_unit}"
        )

    def __repr__(self) -> str:
        return (
            f"ConversionRecord({self.category!r}, {self.value}, "
            f"{self.from_unit!r}, {self.to_unit!r}, {self.result})"
        )


if __name__ == "__main__":
    sample = ConversionRecord("length", 5.0, "km", "mi", 3.1069)
    print(sample)
