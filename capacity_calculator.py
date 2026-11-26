#!/usr/bin/env python3
"""
Homework No. 7: Capacity Requirement Planning (CRP) Calculator
Department of Operations Research / Advanced Management

Calculates:
  1. Total processing time needed per product
  2. Overall processing time required
  3. Machine capacity per unit (hours/year)
  4. Number of machines required
"""

import math
import sys


def print_banner():
    print("=" * 65)
    print("   OPERATIONS RESEARCH - HOMEWORK NO. 7: CAPACITY PLANNING")
    print("=" * 65)


def calculate_machine_capacity(shifts_per_day=1, hours_per_shift=7, days_per_year=280):
    """Calculates annual operating hours available per machine."""
    return shifts_per_day * hours_per_shift * days_per_year


def get_float_input(prompt, min_val=None, max_val=None, default=None):
    """Safely prompt user for a float with optional min/max validation."""
    while True:
        suffix = f" [default: {default}]: " if default is not None else ": "
        user_input = input(prompt + suffix).strip()

        if user_input == "" and default is not None:
            return float(default)

        try:
            val = float(user_input)
            if min_val is not None and val < min_val:
                print(f"  ⚠️ Warning: Recommended minimum is {min_val}. (Entered: {val})")
            if max_val is not None and val > max_val:
                print(f"  ⚠️ Warning: Recommended maximum is {max_val}. (Entered: {val})")
            return val
        except ValueError:
            print("  ❌ Please enter a valid numerical value.")


def run_interactive_calculator():
    print_banner()

    # 1. Operating parameters
    print("\n--- [Step 1: Facility Operating Parameters] ---")
    print("Default facility setting: 1 shift/day, 7 hours/shift, 280 days/year")
    use_default_facility = input("Use default facility parameters? (Y/n): ").strip().lower()

    if use_default_facility in ("", "y", "yes"):
        shifts = 1
        hours = 7.0
        days = 280
    else:
        shifts = int(get_float_input("Enter shifts per day", min_val=1, default=1))
        hours = get_float_input("Enter hours per shift", min_val=1, default=7)
        days = get_float_input("Enter working days per year", min_val=1, default=280)

    cap_per_machine = calculate_machine_capacity(shifts, hours, days)
    print(f"\n=> Available Processing Capacity per Machine = {shifts} × {hours} × {days} = {cap_per_machine:,.2f} hours/year\n")

    # 2. Product data input
    print("--- [Step 2: Enter Product Details] ---")
    print("Specified ranges from problem:")
    print("  • Annual Demand : 100 to 800 yearly")
    print("  • Processing Time: 2 to 5 hours per unit")
    
    use_default_products = input("\nUse sample values (P1: 400@3h, P2: 600@2h, P3: 300@4h, P4: 500@5h)? (Y/n): ").strip().lower()

    products = []
    if use_default_products in ("", "y", "yes"):
        products = [
            {"product": 1, "demand": 400.0, "time": 3.0},
            {"product": 2, "demand": 600.0, "time": 2.0},
            {"product": 3, "demand": 300.0, "time": 4.0},
            {"product": 4, "demand": 500.0, "time": 5.0},
        ]
    else:
        num_products = int(get_float_input("How many products do you want to calculate for?", min_val=1, default=4))
        for i in range(1, num_products + 1):
            print(f"\nProduct #{i}:")
            demand = get_float_input(f"  Annual Demand (100–800)", min_val=100, max_val=800, default=400)
            time = get_float_input(f"  Processing Time per unit in hours (2–5)", min_val=2, max_val=5, default=3)
            products.append({"product": i, "demand": demand, "time": time})

    # 3. Calculation & Tabulation
    total_processing_time = 0.0
    for p in products:
        p["total_time"] = p["demand"] * p["time"]
        total_processing_time += p["total_time"]

    exact_machines = total_processing_time / cap_per_machine if cap_per_machine > 0 else 0
    machines_needed = math.ceil(exact_machines)

    # 4. Display Results
    print("\n" + "=" * 65)
    print("                       FINAL RESULTS TABLE")
    print("=" * 65)
    print(f"{'Product':<10} | {'Annual Demand':<15} | {'Processing Time':<18} | {'Total Time Needed':<18}")
    print("-" * 65)

    for p in products:
        print(f"Product {p['product']:<2} | {p['demand']:<15,.0f} | {p['time']:<18.2f} | {p['total_time']:<18,.2f} hrs")

    print("-" * 65)
    print(f"{'TOTAL':<10} | {'-':<15} | {'-':<18} | {total_processing_time:<18,.2f} hrs")
    print("=" * 65)

    # 5. Formula & Step-by-step Solution
    print("\n--- [Step 3: Machine Capacity Requirement Calculation] ---")
    print(f"Formula:")
    print("  Units of capacity needed = Total Processing Time Needed / Processing Time Capacity per unit")
    print(f"\nCalculations:")
    print(f"  1. Processing capacity per machine = {hours} hrs/shift × {shifts} shift(s) × {days} days = {cap_per_machine:,.2f} hrs/year")
    print(f"  2. Total processing time needed    = {total_processing_time:,.2f} hours")
    print(f"  3. Exact capacity units required  = {total_processing_time:,.2f} / {cap_per_machine:,.2f} = {exact_machines:.4f}")
    print(f"  4. Integer machines needed (ceil) = {machines_needed} machines")
    print(f"\n✅ CONCLUSION: The department requires {machines_needed} machine(s) to satisfy the annual demand.")
    print("=" * 65)

    # 6. Optional CSV export
    export = input("\nDo you want to export this result to a CSV file? (y/N): ").strip().lower()
    if export in ("y", "yes"):
        filename = "capacity_results.csv"
        with open(filename, "w") as f:
            f.write("Product,Annual Demand,Processing Time (hrs),Total Processing Time (hrs)\n")
            for p in products:
                f.write(f"Product {p['product']},{p['demand']},{p['time']},{p['total_time']}\n")
            f.write(f"TOTAL,,,{total_processing_time}\n\n")
            f.write(f"Annual Capacity Per Machine (hrs),,,{cap_per_machine}\n")
            f.write(f"Exact Machines Ratio,,,{exact_machines:.4f}\n")
            f.write(f"Required Machines (Ceil),,,{machines_needed}\n")
        print(f"📁 Report saved to {filename} successfully!\n")


if __name__ == "__main__":
    run_interactive_calculator()
