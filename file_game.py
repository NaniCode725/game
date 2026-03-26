import random

ready_to_play = False

while ready_to_play == False:
    player = input('rock, paper, or scissors?').lower()
    options =['rock', 'paper', 'scissors']
    if player not in options:
        print('loser20')
    else:
        ready_to_play = True    

computer = random.choice(options)
print(f'You selected {player} and computer selected {computer}')    

if player == computer:
    print("Its a tie!")

elif (player == 'rock' and computer == 'scissors') or \
      (player == 'paper' and computer == 'rock') or \
      (player == 'scissors' and computer == 'paper'):
    print('You win!')

else:
    print('Computer wins!')    