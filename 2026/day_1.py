from solver import AOCSolver

from math import prod

class Day1Solver(AOCSolver):
    def __init__(self):
        super().__init__(1)

    def get_input(self, file_name: str):
        with open(file_name, "r") as f:
            return [int(line) for line in f.readlines()]

    def solve_first_part(self, input: list):
        count_dict = {x: input.count(x) for x in set(input)}
        sorted_labels = [item[0] for item in sorted(count_dict.items(), key=lambda x: x[1], reverse=True)]
        return prod(sorted_labels[:3])

    def solve_second_part(self, input:list):
        count_dict = {x: input.count(x) for x in set(input)}
        sorted_labels = [item[0] for item in sorted(count_dict.items(), key=lambda x: x[1])]
        return prod(sorted_labels[:3])