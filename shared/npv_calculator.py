from dataclasses import dataclass


@dataclass
class YearData:
    year: int
    benefit: float
    cost: float
    discount_factor: float

    @property
    def net_cash_flow(self):
        return self.benefit - self.cost

    @property
    def discounted_cash_flow(self):
        return self.net_cash_flow * self.discount_factor


class NPVCalculator:

    def __init__(self, project_name, yearly_data):
        self.project_name = project_name
        self.yearly_data = yearly_data

    def calculate_npv(self):
        return sum(
            year.discounted_cash_flow
            for year in self.yearly_data
        )

    def display_results(self):

        print("=" * 60)
        print(f"PROJECT: {self.project_name}")
        print("=" * 60)

        print(
            f"{'Year':<8}"
            f"{'Benefit':<12}"
            f"{'Cost':<12}"
            f"{'Net Cash Flow':<16}"
            f"{'DCF':<12}"
        )

        for year in self.yearly_data:

            print(
                f"{year.year:<8}"
                f"{year.benefit:<12,.2f}"
                f"{year.cost:<12,.2f}"
                f"{year.net_cash_flow:<16,.2f}"
                f"{year.discounted_cash_flow:<12,.2f}"
            )

        npv = self.calculate_npv()

        print("-" * 60)
        print(f"TOTAL NPV: ${npv:,.2f}")
        print("=" * 60)

        return npv