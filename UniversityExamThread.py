import threading
import random
import time

# ---------------------------------
# AnswerSheet Class
# ---------------------------------
class AnswerSheet:
    def __init__(self, student_name):
        self.student_name = student_name
        self.marks = None


# ---------------------------------
# Evaluator Thread Class
# ---------------------------------
class EvaluatorThread(threading.Thread):
    def __init__(self, answer_sheet):
        super().__init__()
        self.answer_sheet = answer_sheet

    def run(self):
        # Sleep randomly to simulate evaluation time
        sleep_time = random.randint(1, 5)
        time.sleep(sleep_time)

        # Assign random marks
        self.answer_sheet.marks = random.randint(35, 100)

        print(f"Evaluated {self.answer_sheet.student_name} | "
              f"Marks: {self.answer_sheet.marks} | "
              f"Time taken: {sleep_time}s")


# ---------------------------------
# Main Execution
# ---------------------------------
if __name__ == "__main__":
    # Create answer sheets
    students = ["Amit", "Neha", "Rahul", "Priya"]
    answer_sheets = [AnswerSheet(name) for name in students]

    # Create evaluator threads
    evaluators = [EvaluatorThread(sheet) for sheet in answer_sheets]

    # Start evaluation
    for evaluator in evaluators:
        evaluator.start()

    # Wait for all evaluations to complete
    for evaluator in evaluators:
        evaluator.join()

    print("\nAll answer sheets evaluated successfully.")
