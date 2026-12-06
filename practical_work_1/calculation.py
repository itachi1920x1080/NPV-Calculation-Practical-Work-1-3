import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from shared.npv_calculator import YearData, NPVCalculator
from shared.verification import verify_npv


# Project 1 Financial Data

project_1_data = [

    YearData(1, 0, 35000, 0.9259),

    YearData(2, 45000, 32000, 0.8573),

    YearData(3, 25000, 17000, 0.7938),

    YearData(4, 35000, 15000, 0.7350),

    YearData(5, 20000, 15000, 0.6806),

]


# Calculate NPV

project_1 = NPVCalculator(
    "Project 1",
    project_1_data
)

npv = project_1.display_results()


# Verify Result

verify_npv(
    calculated_npv=npv,
    expected_npv=3191.80,
    project_name="Project 1"
)