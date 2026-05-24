import cmath
import math
import matplotlib.pyplot as plt


def draw_square(ax, z0, z1):
	v = z1 - z0
	z2 = z1 + v * 1j
	z3 = z0 + v * 1j
	xs = [z.real for z in (z0, z1, z2, z3, z0)]
	ys = [z.imag for z in (z0, z1, z2, z3, z0)]
	ax.plot(xs, ys, color="#8B0000", linewidth=0.8)


def draw_pythagoras(ax, z0, z1, level, angle):
	if level <= 0:
		return

	draw_square(ax, z0, z1)

	if level == 1:
		return

	v = z1 - z0
	z3 = z0 + v * 1j  
	z2 = z1 + v * 1j  

	rot = cmath.exp(1j * (math.pi / 2 - angle))
	z4 = z3 + v * rot * math.cos(angle)

	draw_pythagoras(ax, z3, z4, level - 1, angle)
	draw_pythagoras(ax, z4, z2, level - 1, angle)


def get_recursion_level(default=8, min_level=1, max_level=14):
	raw = input(f"Enter recursion level ({min_level}-{max_level}, default {default}): ").strip()
	if not raw:
		return default
	try:
		val = int(raw)
	except ValueError:
		print(f"Invalid input '{raw}', using default {default}.")
		return default
	return max(min_level, min(max_level, val))


def main():
	level = get_recursion_level()
	angle = math.radians(45)


	fig, ax = plt.subplots(figsize=(8, 8), dpi=120)

	z0 = complex(-0.5, 0)
	z1 = complex(0.5, 0)

	draw_pythagoras(ax, z0, z1, level, angle)

	ax.set_aspect("equal")
	ax.axis("off")
	plt.tight_layout()
	plt.show()


if __name__ == "__main__":
    main()
