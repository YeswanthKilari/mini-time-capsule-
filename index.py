import datetime , textwrap

target_time = datetime.datetime.now().year + 2;
filename = f"openfile_{target_time}.txt";

questions = ["what is your dream job?", "where do you see yourself in 5 years?", "what motivates you?",
             "how do you handle stress and pressure?", "what are your strengths and weaknesses?"]

print(f"Your answers will be saved to a file named {filename}")
answers = [];
for question in questions:
    print(question);
    answer = input("> ").strip();
    answers.append((question, answer));
    print()

print(answers)
header = f"don't open before {target_time}\n\n"

with open(filename, "w") as f:
    f.write(header)
    for question, answer in answers:
        f.write(f"{question}\n")
        wrapped_answer = textwrap.fill(answer, width=70)
        f.write(f"{wrapped_answer}\n\n")
print(f"Your answers have been saved to {filename}.")