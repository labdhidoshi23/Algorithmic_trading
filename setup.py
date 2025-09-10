import os

# Create directory structure
directories = [
    'static/css',
    'static/js', 
    'media',
    'trading/templates/trading',
    'trading/migrations'
]

for directory in directories:
    os.makedirs(directory, exist_ok=True)
    print(f"Created: {directory}")

# Create empty __init__.py files
init_files = [
    'config/__init__.py',
    'trading/__init__.py',
    'trading/migrations/__init__.py'
]

for init_file in init_files:
    with open(init_file, 'w') as f:
        f.write('')
    print(f"Created: {init_file}")

print("\n✅ Directory structure created!")
print("Now copy the file contents from my previous response into each file.")
