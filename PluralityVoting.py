import random
def plurality_voting(ballots):
    return max(set(ballots), key= ballots.count)

def flipVotes(ballots, k):
    if 2*k < len(ballots):
        # Randomly select k distinct votes to flip
        flipped_indexList = random.sample(range(len(ballots)), k)

        # Create a copy of the original votes to flip
        newVotes = ballots.copy()

        # Flip the selected votes
        for i in flipped_indexList:
            newVotes[i] = 1 - ballots[i]

        # Return the new list of votes
        return newVotes

    else:
        # Randomly select k distinct votes to flip
        flipped_indexList = random.sample(range(len(ballots)), len(ballots)-k)

        # Create a copy of the original votes to flip
        newVotes = ballots.copy()

        # Flip the selected votes
        for i in range(len(ballots)):
            if i not in flipped_indexList:
                newVotes[i] = 1 - ballots[i]

        # Return the new list of votes
        return newVotes

def simulate(number_of_voters, votesToFlip):
    randomVotes = [random.choice([0, 1]) for i in range(number_of_voters)]
    originalResult = plurality_voting(randomVotes)

    afterFlip = flipVotes(randomVotes, votesToFlip)
    newResult = plurality_voting(afterFlip)

    return originalResult == newResult

def resultChangeRate(number_of_voters, votesToFlip, numSimulations):
    numChanges = 0
    for simulation in range(numSimulations):
        result = simulate(number_of_voters, votesToFlip)
        if not result:
            numChanges += 1
    print(numChanges / numSimulations * 100, "%")


