import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from shared.npv_calculator import YearData, NPVCalculator


# ==========================================
# PRACTICAL WORK 2
# ==========================================

project_1_data = [
    YearData(1, 3200, 7500, 1.0),
    YearData(2, 3400, 2500, 0.909),
    YearData(3, 2500, 1700, 0.826),
    YearData(4, 3000, 1500, 0.751),
    YearData(5, 7000, 2000, 0.683),
]

project_2_data = [
    YearData(1, 2500, 5500, 1.0),
    YearData(2, 4000, 3500, 0.909),
    YearData(3, 4500, 4000, 0.826),
    YearData(4, 7500, 6000, 0.751),
    YearData(5, 5000, 3000, 0.683),
]

# project_1_data =  [
#     YearData(1,0,37000,0.9259),
#     YearData(2,35000,27000,0.8573),
#     YearData(3,37000,15000,0.7938),
#     YearData(4,30000,13000,0.7350),
#     YearData(5,28000,12000,0.6806),
#                    ]

# project_2_data =  [
#     YearData(1,12000,38000,0.9259),
#     YearData(2,36000,28000,0.8573),
#     YearData(3,37000,19000,0.7938),
#     YearData(4,38300,17000,0.7350),
#     YearData(5,20000,15000,0.6806),
# ]

def main():

    if not project_1_data or not project_2_data:

        print("Please enter Practical Work 2 data.")

        return

    for project_name, yearly_data in (
        ("Project 1", project_1_data),
        ("Project 2", project_2_data),
    ):
        project = NPVCalculator(project_name, yearly_data)
        project.display_results()


if __name__ == "__main__":

    main()