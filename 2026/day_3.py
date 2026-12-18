from solver import AOCSolver
from typing import Set

class Day3Solver(AOCSolver):
    
    def __init__(self):
        super().__init__(3)

    def get_input(self, file_name: str):
        with open(file_name, "r") as f:
            input_str = f.read()
        return self.treat_input(input_str)

    @staticmethod
    def treat_input(input:str) -> Set:
        return {(x,y) for x, row in enumerate(input.split("\n")) for y, char in enumerate(row) if char == "#"}


    def solve_first_test(self, expected_answer_first_part):
        # 1 square
        test_inputs = ["#...#\n.....\n.....\n.....\n#...#"]
        test_inputs.append(".#..#\n.....\n.....\n.#..#\n.....")
        test_inputs.append(".....\n.....\n.##..\n.##..\n.....")
        test_inputs.append("#.###\n.##.#\n##.##\n.#.#.\n.##.#")
        # 2 squares
        test_inputs.append("#..#\n.##.\n.##.\n#..#")
        test_inputs.append("#...#\n.....\n..#.#\n.....\n#.#.#")
        test_inputs.append("#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#")
        test_inputs.append(".##..\n.##.#\n.....\n#.##.\n..##.")
        # more squares
        test_inputs.append("#.#.#\n.....\n#.#.#\n.....\n#.#.#")
        test_inputs.append("#####\n#####\n#####\n#####\n#####")
        
        expected_results = [1, 1, 1, 1, 2, 2, 2, 2, 5, 30]
        return all(self.solve_first_part(self.treat_input(input)) == expected for input, expected in zip(test_inputs, expected_results))

    def solve_second_test(self, expected_answer_second_part):
        # 1 square
        test_inputs = ["#...#\n.....\n.....\n.....\n#...#"]
        test_inputs.append(".#...\n....#\n.....\n#....\n...#.")
        test_inputs.append("..#..\n.....\n#...#\n.....\n..#..")
        test_inputs.append("....#..\n.......\n#......\n.......\n......#\n.......\n..#....")
        # 6 squares
        test_inputs.append("#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#")
        test_inputs.append("..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..")
        # 5 squares
        test_inputs.append("#.###\n.##.#\n##.##\n.#.#.\n.##.#")
        # 196 squares
        test_inputs.append("#######\n#######\n#######\n#######\n#######\n#######\n#######")
        expected_results = [1,1,1,1,6,6,5,196]
        return all(self.solve_second_part(self.treat_input(input)) == expected for input, expected in zip(test_inputs, expected_results))

    def solve_first_part(self, input: Set):
        max_size = max(max(tree[0], tree[1]) for tree in input)
        number_squares = 0
        for tree in input:
            for square_size in range(1, 1 + max_size - max(tree[0], tree[1])):
                if ((tree[0] + square_size, tree[1]) in input) and ((tree[0], tree[1] + square_size) in input) and ((tree[0] + square_size, tree[1] + square_size) in input):
                    number_squares += 1
        return number_squares

    def solve_second_part(self, input:Set):
        number_squares = 0
        while len(input) > 3:
            current_node = input.pop()
            for second_node in input:
                vector = (second_node[0] - current_node[0], second_node[1] - current_node[1])
                perp_vector = (vector[1], -vector[0])
                third_node = (current_node[0] + perp_vector[0], current_node[1] + perp_vector[1])
                fourth_node = (second_node[0] + perp_vector[0], second_node[1] + perp_vector[1])
                if third_node in input and fourth_node in input:
                    number_squares += 1
        return number_squares