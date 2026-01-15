"""
Farm Input & Yield Estimator
Version: 1.0
Author: EBAxCodes
Description:
A command-line application that estimates crop yield, input cost,
revenue, and profit for selected crops based on land size and fertilizer use.

Constraints:
- No GUI
- No Web interface
- No Machine Learning
- No File saving
- No Databases
- No APIs
"""

from typing import Dict, Union

# --------------------------------------------------
# Configuration & Reference Data
# --------------------------------------------------

CURRENCY = "GH₡"
SEPARATOR = "=" * 60

CROP_DATA: Dict[str, Dict[str, float]] = {
    "maize": {
        "yield_per_hectare": 3.0,
        "price_per_tonne": 2500.0
    },
    "rice": {
        "yield_per_hectare": 2.5,
        "price_per_tonne": 3200.0
    },
    "cassava": {
        "yield_per_hectare": 12.0,
        "price_per_tonne": 600.0
    }
}

FERTILIZER_COST: Dict[str, float] = {
    "npk": 18.0,
    "urea": 15.0,
    "none": 0.0
}

# --------------------------------------------------
# Input Utilities
# --------------------------------------------------

def get_positive_float(prompt: str) -> float:
    """
    Prompt the user until a valid positive float is entered.
    """
    value: float
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("❌ Value must be greater than 0.")
            else:
                return value
        except ValueError:
            print("❌ Invalid input. Please enter a numeric value.")


def get_choice(prompt: str, options: Dict[str, float]) -> str:
    """
    Prompt the user to select a valid option from the provided dictionary keys.
    """
    options_list = ", ".join(option.capitalize() for option in options)
    while True:
        choice = input(f"{prompt} ({options_list}): ").strip().lower()
        if choice in options:
            return choice
        print("❌ Invalid choice. Please select a valid option.")


def confirm(prompt: str) -> bool:
    """
    Ask the user to confirm an action with Y/N.
    """
    while True:
        response = input(f"{prompt} (Y/N): ").strip().lower()
        if response in ("y", "yes"):
            return True
        if response in ("n", "no"):
            return False
        print("❌ Please respond with 'y' or 'n'.")

# --------------------------------------------------
# Display Utilities
# --------------------------------------------------

def display_header(title: str) -> None:
    """
    Display a formatted header.
    """
    print(SEPARATOR)
    print(title.center(60))
    print(SEPARATOR)


def display_results(data: Dict[str, Union[str, float]]) -> None:
    """
    Display estimation results in a structured format.
    """
    print("\n" + SEPARATOR)
    print("ESTIMATION SUMMARY".center(60))
    print(SEPARATOR)

    for label, value in data.items():
        if isinstance(value, (int, float)):
            print(f"{label:<35}: {value:>15,.2f}")
        else:
            print(f"{label:<35}: {value}")

    print(SEPARATOR)

# --------------------------------------------------
# Core Logic
# --------------------------------------------------

def run_estimation() -> None:
    """
    Run a single estimation cycle.
    """
    display_header("FARM INPUT & YIELD ESTIMATION")

    crop = get_choice("Select crop", CROP_DATA)
    land_size = get_positive_float("Enter land size (hectares): ")

    fertilizer = get_choice("Select fertilizer", FERTILIZER_COST)
    fertilizer_quantity = 0.0
    if fertilizer != "none":
        fertilizer_quantity = get_positive_float(
            "Enter fertilizer quantity (kg): "
        )

    yield_per_hectare = CROP_DATA[crop]["yield_per_hectare"]
    price_per_tonne = CROP_DATA[crop]["price_per_tonne"]

    estimated_yield = land_size * yield_per_hectare
    fertilizer_cost = fertilizer_quantity * FERTILIZER_COST[fertilizer]
    revenue = estimated_yield * price_per_tonne
    profit = revenue - fertilizer_cost

    results = {
        "Crop": crop.capitalize(),
        "Land Size (hectares)": land_size,
        "Estimated Yield (tonnes)": estimated_yield,
        f"Fertilizer Cost ({CURRENCY})": fertilizer_cost,
        f"Estimated Revenue ({CURRENCY})": revenue,
        f"Estimated Profit ({CURRENCY})": profit
    }

    display_results(results)

# --------------------------------------------------
# Program Entry Point
# --------------------------------------------------

def main() -> None:
    """
    Program entry point.
    """
    while True:
        run_estimation()
        if not confirm("\nWould you like to perform another estimation?"):
            print("\nThank you for using the Farm Input & Yield Estimator.")
            print("Exiting program...")
            break


if __name__ == "__main__":
    main()
