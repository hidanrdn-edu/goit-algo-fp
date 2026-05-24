from collections import Counter
import random

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


def simulate_dice_rolls(rolls_count):
	counts = Counter()

	for _ in range(rolls_count):
		dice_sum = random.randint(1, 6) + random.randint(1, 6)
		counts[dice_sum] += 1

	return counts


def analytical_probabilities():
	return {2: 1 / 36, 3: 2 / 36, 4: 3 / 36, 5: 4 / 36, 6: 5 / 36, 7: 6 / 36, 8: 5 / 36, 9: 4 / 36, 10: 3 / 36, 11: 2 / 36, 12: 1 / 36}


def print_table(simulation_counts, total_rolls):
	exact_probabilities = analytical_probabilities()
	print(f"Monte Carlo simulation with {total_rolls} rolls")
	print("Sum | Monte Carlo | Analytical | Difference")
	print("----+-------------+------------+-----------")

	max_difference = 0.0

	for dice_sum in range(2, 13):
		simulated_probability = simulation_counts[dice_sum] / total_rolls
		analytical_probability = exact_probabilities[dice_sum]
		difference = abs(simulated_probability - analytical_probability)
		max_difference = max(max_difference, difference)
		print(
			f"{dice_sum:>3} | {simulated_probability:>11.2%} | {analytical_probability:>10.2%} | {difference:>9.2%}"
		)

	print(f"Maximum absolute difference: {max_difference:.2%}")


def draw_chart(simulation_counts, total_rolls, output_file="task7_monte_carlo.png"):
	exact_probabilities = analytical_probabilities()
	sums = list(range(2, 13))
	simulated = [simulation_counts[dice_sum] / total_rolls for dice_sum in sums]
	analytical = [exact_probabilities[dice_sum] for dice_sum in sums]

	fig, ax = plt.subplots(figsize=(10, 6))
	bar_width = 0.4
	positions = list(range(len(sums)))

	ax.bar([position - bar_width / 2 for position in positions], simulated, width=bar_width, label="Monte Carlo")
	ax.bar([position + bar_width / 2 for position in positions], analytical, width=bar_width, label="Analytical")

	ax.set_xticks(positions)
	ax.set_xticklabels(sums)
	ax.set_xlabel("Dice sum")
	ax.set_ylabel("Probability")
	ax.set_title("Two dice probabilities")
	ax.legend()
	ax.grid(axis="y", alpha=0.3)

	plt.tight_layout()
	plt.savefig(output_file, dpi=150)
	plt.close(fig)
	print(f"Chart saved to {output_file}")


def main():
	rolls_count = 100000
	simulation_counts = simulate_dice_rolls(rolls_count)
	print_table(simulation_counts, rolls_count)
	draw_chart(simulation_counts, rolls_count)


if __name__ == "__main__":
	main()
