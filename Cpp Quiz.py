print("Welcome to My C++ Quiz")

playing = input("Do you want to play? (yes/no): ")
score = 0

if playing != "yes":
    quit()

print("Great! Let's get started.")

answer = input("1. What is the correct syntax to output 'Hello World' in C++?\n"
               "a) cout << 'Hello World';\n"
               "b) print('Hello World');\n"
               "c) echo 'Hello World';\n"
               "d) System.out.println('Hello World');\n"
               "Your answer: ")
if answer.lower() == "a":
    print("Correct!")
    score += 1
else:
    print("Incorrect. The correct answer is a)")

answer = input("2. Which of the following is a valid C++ data type?\n"
               "a) integer\n"
               "b) int\n"
               "c) num\n"
               "d) float64\n"
               "Your answer: ")
if answer.lower() == "b":
    print("Correct!")
    score += 1
else:
    print("Incorrect. The correct answer is b)")

answer = input("3. How do you declare a variable in C++?\n"
               "a) var x = 10;\n"
               "b) int x = 10;\n"
               "c) x: int = 10;\n"
               "d) let x = 10;\n"
               "Your answer: ")
if answer.lower() == "b":
    print("Correct!")
    score += 1
else:
    print("Incorrect. The correct answer is b)")

answer = input("4. What is the correct way to create a function in C++?\n"
               "a) function myFunction() {}\n"
               "b) void myFunction() {}\n"
               "c) def myFunction() {}\n"
               "d) func myFunction() {}\n"
               "Your answer: ")
if answer.lower() == "b":
    print("Correct!")
    score += 1
else:
    print("Incorrect. The correct answer is b)") 

print (f"You scored {score} out of 4.")
print("Thanks for playing!")

