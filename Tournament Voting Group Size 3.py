import random
def tournament_voting(ballots):
    group_size = 3
    num_groups = len(ballots) // group_size
    winners = []


    # Add winners of each group to the winners list
    for i in range(num_groups):
        group = ballots[i*group_size:(i+1)*group_size]
        group_winner = max(set(group), key=group.count)
        winners.append(group_winner)
      
    if(len(winners) == 1):
        # If there's only one winner, return it
        return winners[0]
    else:
        # Recursively call tournament_voting on the winners list
        return tournament_voting(winners)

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
    originalResult = tournament_voting(randomVotes)

    afterFlip = flipVotes(randomVotes, votesToFlip)
    newResult = tournament_voting(afterFlip)

    return originalResult == newResult

def resultChangeRate(number_of_voters, votesToFlip, numSimulations):
    numChanges = 0
    for simulation in range(numSimulations):
        result = simulate(number_of_voters, votesToFlip)
        if not result:
            numChanges += 1
    print(numChanges / numSimulations * 100, "%")
