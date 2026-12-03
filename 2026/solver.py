from abc import ABC, abstractmethod

class AOCSolver(ABC):

    def __init__(self, day_number: int):
        self.day_number = day_number

    def get_test_file_name(self):
        return f"./data/day_{self.day_number}_test.txt"

    def get_prod_file_name(self):
        return f"./data/day_{self.day_number}.txt"

    @abstractmethod
    def get_input(self, file_name:str):
        pass

    @abstractmethod
    def solve_first_part(self, input):
        pass

    @abstractmethod
    def solve_second_part(self, input):
        pass

    def solve_first_test(self, expected_answer_first_part):
        input = self.get_input(self.get_test_file_name())
        answer_first_part = self.solve_first_part(input)
        if expected_answer_first_part != answer_first_part:
            print(f"Current test answer: {answer_first_part} - expected: {expected_answer_first_part}")
            return False
        return True

    def solve_first_prod(self):
        input = self.get_input(self.get_prod_file_name())
        return self.solve_first_part(input)

    def solve_second_test(self, expected_answer_second_part):
            input = self.get_input(self.get_test_file_name())
            answer_second_part = self.solve_second_part(input)
            if expected_answer_second_part != answer_second_part:
                print(f"Current test answer: {answer_second_part} - expected: {expected_answer_second_part}")
                return False
            return True
    
    def solve_second_prod(self):
        input = self.get_input(self.get_prod_file_name())
        return self.solve_second_part(input)

    def solve(self, expected_answer_first_part, expected_answer_second_part=None):
        print(f"Day {self.day_number}\n")
        if self.solve_first_test(expected_answer_first_part):
            print("First test ok")
            print(f"First prod: {self.solve_first_prod()}")
            if self.solve_second_test(expected_answer_second_part):
                print("Second test ok")
                print(f"Second prod: {self.solve_second_prod()}")
            else:
                print("Second test failed")
        else:
            print("First test failed")
        print("\n")
        