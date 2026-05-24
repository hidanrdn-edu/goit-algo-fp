items = {
  "pizza": {"cost": 50, "calories": 300},
  "hamburger": {"cost": 40, "calories": 250},
  "hot-dog": {"cost": 30, "calories": 200},
  "pepsi": {"cost": 10, "calories": 100},
  "cola": {"cost": 15, "calories": 220},
  "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(food_items, budget):
  ordered_items = sorted(
    food_items.items(),
    key=lambda item: item[1]["calories"] / item[1]["cost"],
    reverse=True,
  )

  selected_items = []
  total_cost = 0
  total_calories = 0

  for name, data in ordered_items:
    item_cost = data["cost"]
    item_calories = data["calories"]

    if total_cost + item_cost <= budget:
      selected_items.append(name)
      total_cost += item_cost
      total_calories += item_calories

  return selected_items, total_cost, total_calories


def dynamic_programming(food_items, budget):
  item_names = list(food_items.keys())
  item_count = len(item_names)

  dp = [[0 for _ in range(budget + 1)] for _ in range(item_count + 1)]

  for index in range(1, item_count + 1):
    name = item_names[index - 1]
    item_cost = food_items[name]["cost"]
    item_calories = food_items[name]["calories"]

    for current_budget in range(budget + 1):
      if item_cost <= current_budget:
        dp[index][current_budget] = max(
          dp[index - 1][current_budget],
          dp[index - 1][current_budget - item_cost] + item_calories,
        )
      else:
        dp[index][current_budget] = dp[index - 1][current_budget]

  selected_items = []
  current_budget = budget

  for index in range(item_count, 0, -1):
    if dp[index][current_budget] != dp[index - 1][current_budget]:
      name = item_names[index - 1]
      selected_items.append(name)
      current_budget -= food_items[name]["cost"]

  selected_items.reverse()
  total_cost = sum(food_items[name]["cost"] for name in selected_items)
  total_calories = sum(food_items[name]["calories"] for name in selected_items)

  return selected_items, total_cost, total_calories


def print_result(title, result):
  selected_items, total_cost, total_calories = result
  print(title)
  print(f"  Items: {', '.join(selected_items) if selected_items else 'none'}")
  print(f"  Total cost: {total_cost}")
  print(f"  Total calories: {total_calories}")


def main():
  budget = 100

  greedy_result = greedy_algorithm(items, budget)
  dynamic_result = dynamic_programming(items, budget)

  print(f"Budget: {budget}")
  print_result("Greedy algorithm", greedy_result)
  print_result("Dynamic programming", dynamic_result)


if __name__ == "__main__":
  main()