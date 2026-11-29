import csv
import math
import sys

import matplotlib.pyplot as plt

EXP_5S = 1884 / 2048
N_WORKERS = 6
BURN = 120


def read_csv(path):
	with open(path) as f:
		rows = list(csv.DictReader(f))
	return [float(r["t"]) for r in rows], [float(r["load1"]) for r in rows]


def kernel_updates(t, load):
	ut, ul = [t[0]], [load[0]]
	for i in range(1, len(load)):
		if load[i] != load[i - 1]:
			ut.append(t[i])
			ul.append(load[i])
	return ut, ul


def reconstruct_runnable(ut, ul):
	return ut[1:], [(ul[i] - EXP_5S * ul[i - 1]) / (1 - EXP_5S)
			for i in range(1, len(ul))]


def model(t, l0):
	return [N_WORKERS + (l0 - N_WORKERS) * math.exp(-x / 60) if x <= BURN
		else (N_WORKERS + (l0 - N_WORKERS) * math.exp(-BURN / 60)) *
		math.exp(-(x - BURN) / 60) for x in t]


def main():
	path = sys.argv[1] if len(sys.argv) > 1 else "loadavg.csv"
	out = sys.argv[2] if len(sys.argv) > 2 else "loadavg.png"
	t, load = read_csv(path)
	ut, ul = kernel_updates(t, load)
	nt, n = reconstruct_runnable(ut, ul)

	fig, ax = plt.subplots(figsize=(9, 5), dpi=150)
	ax.step(t, load, where="post", color="#257de0", lw=2,
		label="load1 măsurat (os.getloadavg)")
	ax.plot(t, model(t, load[0]), color="#f47230", lw=2, ls="--",
		label="model: $n + (L_0 - n)e^{-t/60}$")
	ax.scatter(nt, n, s=36, color="#00b894", edgecolor="white", lw=1.5,
		   zorder=3, label="$n_k$ reconstruit (procese runnable)")
	ax.axhline(N_WORKERS, color="#999999", lw=1, ls=":")
	ax.axvline(BURN, color="#999999", lw=1, ls=":")
	ax.text(BURN - 1, 0.25, "workerii termină", color="#666666", fontsize=9,
		ha="right")
	ax.text(2, N_WORKERS + 0.15, f"{N_WORKERS} workeri = {N_WORKERS} CPU",
		color="#666666", fontsize=9)

	ax.set_xlabel("timp (s)")
	ax.set_ylabel("procese")
	ax.set_ylim(0, N_WORKERS + 1.5)
	ax.set_xlim(0, t[-1])
	ax.set_title("Load average-ul întârzie ~60 s; filtrul inversat dă starea reală la 5 s",
		     fontsize=11, loc="left")
	ax.grid(axis="y", color="#e5e5e5", lw=0.8)
	for s in ("top", "right"):
		ax.spines[s].set_visible(False)
	ax.legend(loc="lower right", bbox_to_anchor=(0.9, 0.1), frameon=False,
		  fontsize=9)
	fig.tight_layout()
	fig.savefig(out)


if __name__ == "__main__":
	main()