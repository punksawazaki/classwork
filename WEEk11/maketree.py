import os

def create_tree_structure():
    paths = [
        "tree/c/other_courses/cpp",
        "tree/c/other_courses/python",
        "tree/cpp/other_courses/c",
        "tree/cpp/other_courses/python",
        "tree/python/other_courses/c",
        "tree/python/other_courses/cpp"
    ]

    print("Creating directory structure...")
    
    for path in paths:
        try:
            os.makedirs(path, exist_ok=True)
            print(f"Successfully created: {path}")
        except OSError as e:
            print(f"Error creating {path}: {e}")

    print("\nTree creation complete.")

if __name__ == "__main__":
    create_tree_structure()
