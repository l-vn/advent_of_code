import sys
from pathlib import Path
sys.path.append(str(Path(__file__)))

from day_1 import Day1Solver
from day_2 import Day2Solver
from day_3 import Day3Solver


def main(day:int):

    if not day or day == 1:
        solver = Day1Solver()
        solver.solve(186276, 193050)

    if not day or day == 2:
        solver = Day2Solver()
        solver.solve(None)

    if not day or day == 3:
        solver = Day3Solver()
        solver.solve(None)

if __name__ == "__main__":

    day = None
    main(day)


