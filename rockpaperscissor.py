import random

computer_choice=random.choice(['rock', 'paper', 'scissors'])
user_choice=input("Do you want rock, paper or scissors?")

print("computer's choice is "+computer_choice)
if(computer_choice==user_choice):
    print('It is a Draw.')
elif(computer_choice=='scissors' and user_choice=='rock'):
    print('You Won!')
#elif(computer_choice=='rock' and user_choice=='scissors'):
 #   print("You lost")
elif(computer_choice=='rock' and user_choice=='paper'):
    print('You Won!')
#elif(computer_choice=='paper' and user_choice=='rock'):
 #   print('You lost')
elif(computer_choice=="paper" and user_choice=='scissors'):
    print("You Won!")
#elif(computer_choice=="scissors" and user_choice=="paper"):
 #   print("You Lost")
elif(user_choice not in ('rock','paper','scissors')):
    print("Choose the correct Choice")
else:
    print('You Lost')