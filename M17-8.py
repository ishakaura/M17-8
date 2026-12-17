
# Multiplication Rule of Probability

P_A = float(input("Enter probability of event A: "))
P_B_given_A = float(input("Enter probability of B given A: "))

# Multiplication Rule
P_AB = P_A * P_B_given_A

print("Probability of A and B =", P_AB)
