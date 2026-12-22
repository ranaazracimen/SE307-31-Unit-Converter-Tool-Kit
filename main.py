"""Main CLI entry point for the Unit Converter Toolkit."""
from converters import (
    LENGTH_TO_METERS,
    WEIGHT_TO_KG,
    convert_currency,
    convert_length,
    convert_temperature,
    convert_weight,
)
from models import ConversionRecord
from storage import load_history, load_rates, save_history

WIDTH = 52


def read_float(prompt: str) -> float:
    """Keep asking until the user enters a valid decimal number."""
    while True:
        raw = input(prompt).strip().replace(",", ".")
        try:
            return float(raw)
        except ValueError:
            print("Invalid number. Please try again.")


def show_menu() -> None:
    """Display the main menu."""
    print("\n" + "=" * WIDTH)
    print(f"{'UNIT CONVERTER TOOLKIT (SE307)':^{WIDTH}}")
    print("=" * WIDTH)
    print("1. Length      (m, km, cm, mm, mi, ft, in)")
    print("2. Weight      (kg, g, lb, oz)")
    print("3. Temperature (C, F, K)")
    print("4. Currency    (rates loaded from data/rates.json)")
    print("5. Show conversion history")
    print("6. Clear history")
    print("0. Quit")
    print("-" * WIDTH)


def handle_conversion(
    category: str,
    units_label: str,
    func,
    history: list[ConversionRecord],
    extra_rates: dict[str, float] | None = None,
) -> None:
    """Handle a single conversion flow and save it to history."""
    print(f"\nAvailable units: {units_label}")
    value = read_float("Enter value: ")
    from_unit = input("From unit: ").strip()
    to_unit = input("To unit: ").strip()

    try:
        if extra_rates is not None:
            result = func(value, from_unit, to_unit, extra_rates)
        else:
            result = func(value, from_unit, to_unit)
    except ValueError as exc:
        print(f"Error: {exc}")
        return

    record = ConversionRecord(
        category, value, from_unit.upper(), to_unit.upper(), result
    )
    history.append(record)
    save_history(history)
    print(f"\nResult: {value:,.2f} {from_unit} = {result:,.4f} {to_unit}")


def main() -> None:
    rates, updated = load_rates()
    history = load_history()

    while True:
        show_menu()
        choice = input("Select an option (0-6): ").strip()

        if choice == "0":
            print("Goodbye!")
            break
        elif choice == "1":
            handle_conversion(
                "length", ", ".join(LENGTH_TO_METERS), convert_length, history
            )
        elif choice == "2":
            handle_conversion(
                "weight", ", ".join(WEIGHT_TO_KG), convert_weight, history
            )
        elif choice == "3":
            handle_conversion("temperature", "C, F, K", convert_temperature, history)
        elif choice == "4":
            if not rates:
                print("Currency rates are unavailable.")
                continue
            print(f"(Rates last updated: {updated})")
            handle_conversion(
                "currency", ", ".join(rates.keys()), convert_currency, history, rates
            )
        elif choice == "5":
            if not history:
                print("\nNo conversions recorded yet.")
            else:
                print(f"\n--- Last {len(history)} Conversion(s) ---")
                for i, record in enumerate(history[-10:], start=1):
                    print(f"{i}. {record}")
        elif choice == "6":
            history.clear()
            save_history(history)
            print("\nHistory cleared.")
        else:
            print("Invalid option. Please choose between 0 and 6.")


if __name__ == "__main__":
    main()
