testScoreString = input("Enter test score: ")
classRankString = input("Enter class rank: ")

# Convert string inputs to integers
testScore = int(testScoreString)
classRank = int(classRankString)

# Decision logic based on test score and class rank
if testScore >= 90:
    if classRank >= 25:
        print("Accept")
    else:
        print("Reject")
else:
    if testScore >= 80:
        if classRank >= 50:
            print("Accept")
        else:
            print("Reject")
    else:
        if testScore >= 70:
            if classRank >= 75:
                print("Accept")
            else:
                print("Reject")
        else:
            print("Reject")
