#Typing Speed Test in Python


import time

GREEN = '\033[92m'
RED = '\033[91m'
RESET = '\033[0m'

sample_text = "Python is powerful programming language."
print("Type the following sentence:\n")
print(sample_text)

start_time = time.time()
user_input = input("\nStart typing:  ")
end_time = time.time()
time_taken = end_time - start_time
sample_words = sample_text.split()
user_words = user_input.split()

correct_words = 0 

print("\nResult: \n")

for i in range(len(sample_words)):
    if  i < len(user_words) and user_words[i] == sample_words[i]:
        print(f"{GREEN} {user_words[i]} {RESET}", end = " ")
        correct_words += 1
    else:
        if  i < len(user_words):
            print(f"{RED} {user_words[i] } {RESET}" , end ="  ")
        else: 
            print(RED  + "____"  + RESET , end = "  ")
print() 

accuracy = (correct_words / len(sample_words))*100

wpm = (len(user_words) / time_taken) * 60 


print(f'\nTime taken: {round(time_taken, 2)} seconds')
print(f'Typing Speed: {round(wpm, 2)}WPM')
print(f'Accuracy: {round(accuracy, 2)} %')


