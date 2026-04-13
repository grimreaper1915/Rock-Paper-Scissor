import random

def play_again():

  options = ("Rock", "Paper", "Scissor")
  max_attempts = 5
  attempts = 0
  player_win = 0
  Computer_win = 0


  print(f"You have {max_attempts} to beat computer. Good Luck")

  while attempts < max_attempts:

    Player = None
    Computer = random.choice(options)

    while Player not in options:
      Player = input(f"Attempts {attempts + 1}: Please choose (Rock, Paper and Scissor): ")

    print(f"Player: ", Player)
    print(f"Computer: ", Computer)

    if Player == Computer:
      print("It's Tie")
    elif (Player == "Rock" and Computer == "Scissor") or \
         (Player == "Scissor" and Computer == "Paper") or \
         (Player == "Paper" and Computer == "Rock"):
         
      print("🎉Player Won this Round!")
      player_win += 1
    else:
      print("Computer won this round!")
      Computer_win += 1
    
    attempts += 1


  #Final Results
  print("GAME OVER❗") 
  print(f"Player won {player_win} out of {max_attempts} rounds")
  print(f"Computer won {Computer_win} out of {max_attempts} rounds")

  if player_win > Computer_win:
    print("You are champion🎉")
  elif player_win < Computer_win:
    print("Computer is champion")
  else:
    print("It's a Draw!")

while True:
  play_again()
  again = input("Do you want to play again? (y / n): ")
  if again.strip().lower() != "y":
    print("Thanks for Playing! Good Bye")
    break