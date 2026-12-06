import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from shared.npv_calculator import YearData, NPVCalculator


# ==========================================
# PRACTICAL WORK 3
# ==========================================

project_a_data = [
    YearData(1, 0, 50000, 1.0),
    YearData(2, 25000, 0, 0.9091),
    YearData(3, 25000, 0, 0.8264),
    YearData(4, 40000, 0, 0.7513),
    YearData(5, 10000, 0, 0.6830),
]

project_b_data = [
    YearData(1, 0, 50000, 1.0),
    YearData(2, 35000, 0, 0.9091),
    YearData(3, 30000, 0, 0.8264),
    YearData(4, 20000, 0, 0.7513),
    YearData(5, 15000, 0, 0.6830),
]


def main():

    if not project_a_data or not project_b_data:

        print("Please enter Practical Work 3 data.")

        return

    for project_name, yearly_data in (
        ("Project A", project_a_data),
        ("Project B", project_b_data),
    ):
        project = NPVCalculator(project_name, yearly_data)
        project.display_results()


if __name__ == "__main__":

    main()