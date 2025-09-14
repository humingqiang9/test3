import pandas as pd
import random
import string

# Create a sample DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age': [25, 30, 35, 28, 22],
    'City': ['New York', 'London', 'Paris', 'Tokyo', 'Berlin'],
    'Salary': [50000, 60000, 70000, 55000, 45000]
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

# Filter the DataFrame (e.g., people older than 25)
filtered_df = df[df['Age'] > 25]
print("\nFiltered DataFrame (Age > 25):")
print(filtered_df)

# Generate a random filename
def generate_random_filename(length=8):
    letters = string.ascii_lowercase
    random_name = ''.join(random.choice(letters) for i in range(length))
    return f"{random_name}.py"

# Save the filtered DataFrame to a randomly named .py file
filename = generate_random_filename()
with open(filename, 'w') as f:
    f.write("# Filtered DataFrame\n")
    f.write("import pandas as pd\n\n")
    f.write("# Data\n")
    f.write(f"data = {filtered_df.to_dict('records')}\n\n")
    f.write("# Create DataFrame\n")
    f.write("df = pd.DataFrame(data)\n")
    f.write("print(df)\n")

print(f"\nFiltered DataFrame saved to {filename}")