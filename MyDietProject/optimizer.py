import pandas as pd
import numpy as np

# Load the lists we just made
b_df = pd.read_csv('b_list.csv')
l_df = pd.read_csv('l_list.csv')
d_df = pd.read_csv('d_list.csv')
s_df = pd.read_csv('s_list.csv')

def run_de_algorithm(target_calories, target_protein, gens=50):
    pop_size = 20
    # Bounds: the range of meal IDs the robot can pick
    bounds = [len(b_df)-1, len(l_df)-1, len(d_df)-1, len(s_df)-1]
    
    # Start with random meal combinations
    pop = np.array([[np.random.randint(0, b+1) for b in bounds] for _ in range(pop_size)])
    history = []

    for g in range(gens):
        for i in range(pop_size):
            # Pick 3 random neighbors
            idxs = [idx for idx in range(pop_size) if idx != i]
            r1, r2, r3 = pop[np.random.choice(idxs, 3, replace=False)]
            
            # Mutation & Crossover
            mutant = np.clip(r1 + 0.7 * (r2 - r3), 0, bounds).astype(int)
            
            # Fitness check: Is this meal plan closer to our goal?
            def get_error(ind):
                meals = [b_df.iloc[ind[0]], l_df.iloc[ind[1]], d_df.iloc[ind[2]], s_df.iloc[ind[3]]]
                cal_sum = sum(m['Calories'] for m in meals)
                prot_sum = sum(m['Protein'] for m in meals)
                return np.sqrt((cal_sum - target_calories)**2 + (prot_sum - target_protein)**2)

            if get_error(mutant) < get_error(pop[i]):
                pop[i] = mutant
        
        # Save best error for the graph
        best_err = min([get_error(ind) for ind in pop])
        history.append(best_err)

    best_plan = pop[np.argmin([get_error(ind) for ind in pop])]
    return best_plan, history