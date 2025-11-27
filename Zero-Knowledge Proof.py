import random

def simulate_zkp(trials=20, knows_password=False):
    success_count = 0

    for _ in range(trials):
        # Alice randomly chooses a path
        path_entered = random.choice(['A', 'B'])

        # Bob randomly challenges a path
        challenge = random.choice(['A', 'B'])

        # Prover behavior
        if knows_password:
            # If Alice knows the password, she can always appear from the correct path
            success = True
        else:
            # Malicious prover only succeeds if her guessed path matches Bob's challenge
            success = (path_entered == challenge)

        if success:
            success_count += 1

    # Probability of success
    probability = success_count / trials

    print(f"Successful responses: {success_count}/{trials}")
    print(f"Success probability: {probability:.2f}")

# Run malicious prover simulation
simulate_zkp(trials=20, knows_password=False)
