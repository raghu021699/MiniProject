# Voting System

candidates = {
    "Vijay": 0,
    "Stalin": 0,
    "Pawan": 0
}

# Step 2: Voting loop
while True:
    print("\nCandidates: Vijay , Stalin , Pawan ")
    vote = input("Enter your vote (or type STOP to end): ")

    if vote == "STOP":
        break

    if vote in candidates:
        candidates[vote] += 1
        print("Vote added")
    else:
        print("Invalid candidate")

# Step 3: Display final vote count
print("\nFinal Vote Count:")
for name, count in candidates.items():
    print(name, ":", count)

# Step 4: Display the winner
winner = max(candidates, key=candidates.get)
print("\nWinner:", winner)