from rockPaperScissors import determineWinner, generateComputerMove, playRound

def test_playRound():
    assert playRound("rock", "paper") == 2
    assert playRound("paper", "rock") == 1
    print("pass")


def test_generateComputerMove():
    assert generateComputerMove() in ["rock", "paper", "scissors"]
    print("pass")

def test_determineWinner():
    assert determineWinner("rock", "paper") == "computer"
    assert determineWinner("paper", "rock") == "user"
    assert determineWinner("paper" , "paper") == "draw"
    print("pass")

test_generateComputerMove()
test_determineWinner()
test_playRound()