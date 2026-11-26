# Homework No. 7: Capacity Requirement Planning (CRP) Template

This project provides an automated template to solve **Homework No. 7** from Operations Research / Production Planning.

---

## 📋 Problem Formulation

### 1. Given Facility Parameters
- **Shifts per day:** $1$
- **Hours per shift:** $7\text{ hours}$
- **Working days per year:** $280\text{ days}$

$$\text{Processing Time Capacity per Machine} = 1 \times 7 \times 280 = 1{,}960\text{ hours/year}$$

### 2. Constraints on Product Values
- **Annual Demand:** Between $100$ and $800$ units/year
- **Processing Time:** Between $2$ and $5$ hours/unit

### 3. Core Formulas
$$\text{Total Processing Time Needed for Product } i = \text{Annual Demand}_i \times \text{Processing Time}_i$$

$$\text{Total Processing Time Needed} = \sum_{i=1}^{n} (\text{Annual Demand}_i \times \text{Processing Time}_i)$$

$$\text{Units of Capacity Needed} = \frac{\text{Total Processing Time Needed}}{\text{Processing Time Capacity per Machine (1,960 hrs)}}$$

$$\text{Required Machines} = \lceil \text{Units of Capacity Needed} \rceil \quad (\text{rounded up to the next integer})$$

---

## 🚀 How to Use the Templates

### Option 1: Interactive Web App (`index.html`)
- Simply double-click **`index.html`** in your file manager, or open it in any browser (Chrome, Safari, Edge).
- **Features:**
  - Dynamic live calculations as you type demand or processing times.
  - Add / remove products dynamically.
  - "🎲 Randomize Valid Values" button to automatically generate valid numbers within the $100-800$ and $2-5$ ranges.
  - "🖨️ Print / Save PDF" button for a clean assignment report.

### Option 2: Python Script (`capacity_calculator.py`)
Run the terminal interactive calculator:
```bash
python3 capacity_calculator.py
```
- Prompts for inputs or allows running with sample values.
- Checks validity against range recommendations ($100-800$ and $2-5$).
- Outputs a clean table, full mathematical proof, and an optional CSV export (`capacity_results.csv`).
