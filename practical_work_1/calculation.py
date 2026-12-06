import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from shared.npv_calculator import YearData, NPVCalculator
from shared.verification import verify_npv


# ==========================================
# PRACTICAL WORK 1
# PROJECT 1
# ==========================================

project_1_data = [

    YearData(1, 0, 35000, 0.9259),

    YearData(2, 45000, 32000, 0.8573),

    YearData(3, 25000, 17000, 0.7938),

    YearData(4, 35000, 15000, 0.7350),

    YearData(5, 20000, 15000, 0.6806),

]


# ==========================================
# PROJECT 2
# ==========================================

project_2_data = [

    YearData(1, 15000, 40000, 0.9259),

    YearData(2, 40000, 25000, 0.8573),

    YearData(3, 38000, 25000, 0.7938),

    YearData(4, 19300, 20000, 0.7350),

    YearData(5, 17000, 15000, 0.6806),

]


# ==========================================
# CALCULATE PROJECT 1
# ==========================================

project_1 = NPVCalculator(
    "Project 1",
    project_1_data
)

npv_1 = project_1.display_results()


# ==========================================
# CALCULATE PROJECT 2
# ==========================================

project_2 = NPVCalculator(
    "Project 2",
    project_2_data
)

npv_2 = project_2.display_results()


# ==========================================
# VERIFY PROJECT 1
# ==========================================

verify_npv(
    calculated_npv=npv_1,
    expected_npv=3191.80,
    project_name="Project 1"
)


# ==========================================
# VERIFY PROJECT 2
# ==========================================

verify_npv(
    calculated_npv=npv_2,
    expected_npv=878.10,
    project_name="Project 2"
)


# ==========================================
# PROJECT COMPARISON
# ==========================================

print("\n" + "=" * 60)
print("PROJECT COMPARISON")
print("=" * 60)

print(f"Project 1 NPV: ${npv_1:,.2f}")
print(f"Project 2 NPV: ${npv_2:,.2f}")

if npv_1 > npv_2:

    print("\nRECOMMENDATION: Project 1")

elif npv_2 > npv_1:

    print("\nRECOMMENDATION: Project 2")

else:

    print("\nRECOMMENDATION: Both projects have equal NPV.")

print("=" * 60)