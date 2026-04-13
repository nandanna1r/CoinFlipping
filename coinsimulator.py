import numpy as np
import math 
import matplotlib.pyplot as plt

'''
n = flips
t = trials
results = array of heads counts from trials
target = number of heads we want to calculate probability for
'''
# Simulate a single coin flip

def coinflip():

    result = np.random.choice([0,1])
    return "heads" if result == 1 else "tails" #ooooh pythonic :)

def multipleFlips(n):

    flips = np.random.choice([0,1], size=n)
    heads_count = np.sum(flips)

    return heads_count

# Simulate multiple flips and count heads

def simFlips(n, t):

    matrix = np.random.choice([0,1], size = (t,n))
    headsCount = np.sum(matrix, axis=1)

    return headsCount

def empiricalProb(results, target):

    successes = np.sum(results == target)
    results = successes / len(results)

    return results

def theoreticalProb(n, target):

    combinations = math.comb(n, target)
    probability = combinations * (0.5 ** n)

    return probability

# Plotting the results

def plotResults(results, n, target):

    plt.hist(results, bins=range(n+2), align='left', rwidth=0.8, color='skyblue', edgecolor='black')
    plt.axvline(target, color='red', linestyle='dashed', linewidth=2, label=f'Target: {target} Heads')

    plt.title(f"Distribution of Heads in {n} Flips")
    plt.xlabel("Number of Heads")
    plt.ylabel("Frequency")
    
    plt.xticks(range(n+1))
    plt.grid(axis='y', alpha=0.5)
    plt.legend()

    plt.show()


# Prove CLT

def proveCLT(sample_sizes, num_trials):
    fig, axes = plt.subplots(1, len(sample_sizes), figsize=(15, 5))
    fig.suptitle("Central Limit Theorem: Distribution of Sample Proportions (Heads)", fontsize=14)

    for i, size in enumerate(sample_sizes):
        
        heads = simFlips(size, num_trials)
        
        proportions = heads / size
        
        ax = axes[i]
        ax.hist(proportions, bins=30, density=True, color='lightgreen', edgecolor='black', alpha=0.7)
        
        mu = 0.5 
        sigma = math.sqrt((0.5 * 0.5) / size)  # Standard Error
        
        x = np.linspace(mu - 4*sigma, mu + 4*sigma, 100)
        y = (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)
        
        ax.plot(x, y, 'r-', linewidth=2, label='Normal Curve')
        ax.set_title(f"Sample Size (N): {size}")
        ax.set_xlabel("Proportion of Heads")

        if i == 0:
            ax.set_ylabel("Density")
    
        ax.legend()
        ax.grid(axis='y', alpha=0.5)

    plt.tight_layout()
    plt.show()


# User Interface and testing
if __name__ == "__main__":
    print("\n" + "="*40)
    print("Coin Flip Simulator Initiated:")
    print("="*40 + "\n")

    try:
        n = int(input("Flip ___ coins? (e.g., 10): "))
        target = int(input(f"Desired number of heads to determine probability for: (0 to {n}): "))
        t = int(input("Number of simulation trials? (e.g., 10000): "))

        if target > n or target < 0:
            print(f"Invalid target. Please enter a number between 0 and {n}.")
            exit()
        else: 
            print(f"Simulating {n} flips {t} times to calculate probability of getting exactly {target} heads...")

            results = simFlips(n, t)
            emp_prob = empiricalProb(results, target)
            theo_prob = theoreticalProb(n, target)

            print("-" * 30)
            print(f"Target: Exactly {target} heads in {n} flips.")
            print(f"Empirical (Simulated) Probability: {emp_prob:.4f} ({emp_prob * 100:.2f}%)")
            print(f"Theoretical (Math) Probability: {theo_prob:.4f} ({theo_prob * 100:.2f}%)")
            print("-" * 30)

            print("Plotting results...")
            plotResults(results, n, target)

            show_clt = input("\nWould you like to see the Central Limit Theorem demonstration? (y/n): ").strip().lower()
            if show_clt == 'y':
                print("Generating Central Limit Theorem graphs...")
                clt_sizes = [5, 30, 100]  # Sample sizes: add/remove to 
                proveCLT(clt_sizes, t)
                
            print("\nSimulation Complete. Goodbye!\n")

    except ValueError:
        print("\nInvalid input! Please enter whole numbers only (digits). Restart the script to try again.") 