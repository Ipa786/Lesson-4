Amount = int(input("Enter the amount for Withdrawal"))

note_1 = Amount//100
notes_2 = (Amount%100)//50
notes_3 = ((Amount%100)%50)//10

print("Notes of 100 rupees:", note_1)
print("Notes of 50 rupees:", notes_2)
print("Notes of 10 rupees:", notes_3)