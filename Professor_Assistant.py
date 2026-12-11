import random

# Display welcome message
print("Welcome to professor assistant version 1.0.")

# Get professor's name
name = input("Enter your name: ").strip()

# Greet the professor
print(f"Hello Professor {name}, I am here to help you create exams from a question bank.")

# Ask whether to create an exam
decision = input("Do you want to continue? (yes/no): ").strip().lower()

while True:
    # Check the professor's decision
    if decision == "yes":
        print("Let's continue.")

        # Get the question bank file path safely
        while True:
            file_path = input("Please enter the path to the Question Bank: ").strip()
            try:
                with open(file_path, "r") as file:
                    content = file.readlines()
                break
            except FileNotFoundError:
                print("File not found! Please check the file name and try again.")

        # Separate questions and answers
        questions = content[0::2]
        answers = content[1::2]

        # Make sure the file has valid question-answer pairs
        max_pairs = min(len(questions), len(answers))
        if max_pairs == 0:
            print("The question bank is empty or formatted incorrectly.")
            break

        # Get the number of question-answer pairs
        while True:
            try:
                number_of_pairs = int(input(f"Enter number of pairs (1 to {max_pairs}): "))
                if 1 <= number_of_pairs <= max_pairs:
                    break
                print("Invalid number!")
            except ValueError:
                print("Invalid number! Please enter a whole number.")

        # Get the output file name
        output_file = input("Where do you want to save your exam? ").strip()

        # Generate unique random indices
        selected_indices = random.sample(range(max_pairs), number_of_pairs)

        # Create the exam output file
        with open(output_file, "w") as exam_file:
            exam_file.write("Exam Questions\n\n")

            # Write selected questions and answers
            for number, index in enumerate(selected_indices, start=1):
                exam_file.write(f"Q{number}. {questions[index].strip()}\n")
                exam_file.write(f"Answer: {answers[index].strip()}\n\n")

        # Display success message (unindented outside the 'with' block)
        print(f"Professor {name}, your exam file '{output_file}' has been created successfully!")

        # Ask to create another exam
        decision = input("Do you want to create another exam? (yes/no): ").strip().lower()
        if decision == "no":
            print("Goodbye!")
            break

    elif decision == "no":
        print("Goodbye!")
        break

    else:
        decision = input("Invalid input. Please type 'yes' or 'no': ").strip().lower()
