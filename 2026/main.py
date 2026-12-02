import sys
from pathlib import Path
sys.path.append(str(Path(__file__)))

from day_1 import Day1Solver


def main(day:int):

    if not day or day == 1:
        solver = Day1Solver()
        solver.solve(186276, 193050)

if __name__ == "__main__":

    day = None
    main(day)


