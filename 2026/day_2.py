from solver import AOCSolver

class Day2Solver(AOCSolver):
    
    def __init__(self):
        super().__init__(2)
        self.WAY = "roygbv"

    def get_input(self, file_name: str):
        with open(file_name, "r") as f:
            return f.read()

    def solve_first_test(self, expected_answer_first_part):
        test_inputs = ["roygbv", "vbgyor", "vvvvvv"]
        expected_results = [11, 30, 35]
        return all(self.solve_first_part(input) == expected for input, expected in zip(test_inputs, expected_results))

    def solve_second_test(self, expected_answer_first_part):
        test_inputs = ["vrvbvg", "groovyyoyo", "roygbvroygbvroygbv"]
        expected_results = [33, 55, 103]
        return all(self.solve_second_part(input) == expected for input, expected in zip(test_inputs, expected_results))

    def solve_first_part(self, input: list):
        current_char = 0
        total_distance = 0
        for char in input:
            char_to_attain = self.WAY.find(char)
            if char_to_attain <= current_char:
                total_distance += len(self.WAY)
            total_distance += char_to_attain - current_char
            current_char = char_to_attain
        return total_distance

    def solve_second_part(self, input:list):
        char_dict = {char: input.count(char) for char in self.WAY}
        new_string = "".join(char * char_dict[char] for char in "rvbgyo" if char in char_dict)
        return self.solve_first_part(new_string)