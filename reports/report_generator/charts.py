from pathlib import Path
import matplotlib.pyplot as plt


class ChartGenerator:

    def __init__(self):
        self.output_dir = Path("reports/build/assets")
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def generate_summary_chart(self, summary):

        values = [summary["passed"], summary["failed"], summary["skipped"]]

        labels = ["Passed", "Failed", "Skipped"]

        colors = ["#16A34A", "#DC2626", "#F59E0B"]

        plt.figure(figsize=(5, 5))

        plt.pie(values, labels=labels, colors=colors, autopct="%1.0f%%", startangle=90)

        plt.title("Execution Summary")

        plt.tight_layout()

        plt.savefig(self.output_dir / "summary_chart.png", dpi=200)

        plt.close()

        values = []
        labels = []
        colors = []

        if summary["passed"]:
            values.append(summary["passed"])
            labels.append("Passed")
            colors.append("#16A34A")

        if summary["failed"]:
            values.append(summary["failed"])
            labels.append("Failed")
            colors.append("#DC2626")

        if summary["skipped"]:
            values.append(summary["skipped"])
            labels.append("Skipped")
            colors.append("#F59E0B")

        if not values:
            return

        plt.figure(figsize=(5, 5))

        plt.pie(
            values,
            labels=labels,
            colors=colors,
            autopct="%1.0f%%",
            startangle=90,
            wedgeprops=dict(width=0.45),
        )

        plt.title("Execution Summary")

        print(self.output_dir / "summary_chart.png")
        plt.tight_layout()
        plt.savefig(self.output_dir / "summary_chart.png", dpi=200, bbox_inches="tight")

        # plt.close()
        chart_path = self.output_dir / "summary_chart.png"

        plt.savefig(chart_path, dpi=200, bbox_inches="tight")

        print("Exists after save:", chart_path.exists())
        print("Absolute path:", chart_path.resolve())

        plt.close()

        print("Summary:", summary)
        print("Saving to:", self.output_dir / "summary_chart.png")
