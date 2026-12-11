#import random module
import random

# Display welcome message
print(" Welcome to professor assistant version 1.0.")

# Get professor's name
name=input("Enter your name:")

# Greet the professor
print(" Hello Professor", name, "I am here to help you create exams from a question bank.")

# Ask whether to create an exam
decision = input (" Do you want to continue?")
while True:

  

    # Check the professor's decision
    if decision.lower() == "yes":
        print(" Let's continue . ")

    # Get the question bank file path    
        file_path = input(" Please Enter the path to the Question Bank:")
        with open(file_path,"r")as file:

    # Read the question bank file        
            content = file.readlines()

    # Separate questions and answers        
        questions = content[0::2]
        answers = content[1::2]



    # Get the number of question-answer pairs    
        while True:
            try:
                number_of_pairs=int(input("Enter number_of_pairs:"))

                if 1 <= number_of_pairs <= len(questions) :
                    break

                print("Invalid number!")

            except ValueError:  

                print("Invalid number!")  

    # Get the output file name    
        output_file = input("where do you want to save your exam? ") 

        # Store selected question indices
        selected_indices = []

    # generate  random indices
        for i in range(number_of_pairs):
            random_index = random.randint(0,len(questions) - 1)
            # Avoid duplicate indices
            while random_index in selected_indices:
                random_index = random.randint(0, len(questions) - 1)

            selected_indices.append(random_index)        
        

        #create the exam output file
        with open(output_file,"w") as exam_file:
            exam_file.write("Exam Questions\n")

            #write selected questions and answers
            for number, index in enumerate(selected_indices, start=1):
                exam_file.write(f"Q{number}. {questions[index].strip()}\n")
                exam_file.write(f"Answer: {answers[index].strip()}\n\n")

        #display success message
            print(f"Professor {name} , your exam file {output_file} has been created successfully!")

        decision= input("Do you want to create another exam? (yes/no)")
        if decision.lower() == "no":
            print("Goodbye!")
            break
             
        


            



    # Exit the program if the answer is no          
    else:
        print("Goodbye!")
        break

