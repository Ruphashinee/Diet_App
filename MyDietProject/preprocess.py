import pandas as pd
import numpy as np

# Load your file
df = pd.read_csv('Food_and_Nutrition__.csv')

# This part splits the big file into Breakfast, Lunch, Dinner, and Snacks
def create_lib(col_name, share):
    cols = ['Calories', 'Protein', 'Carbohydrates', 'Fat']
    # We take the average nutrients for each meal name
    lib = df.groupby(col_name)[cols].mean() * share
    lib = lib.reset_index().rename(columns={col_name: 'Name'})
    # We add a fake price (Multi-objective requirement)
    lib['Cost'] = (lib['Calories'] * 0.01 + np.random.rand(len(lib)) * 2).round(2)
    return lib

# Save 4 small files
create_lib('Breakfast Suggestion', 0.25).to_csv('b_list.csv', index=False)
create_lib('Lunch Suggestion', 0.30).to_csv('l_list.csv', index=False)
create_lib('Dinner Suggestion', 0.35).to_csv('d_list.csv', index=False)
create_lib('Snack Suggestion', 0.10).to_csv('s_list.csv', index=False)

print("Step 1 Complete: Lists created!")