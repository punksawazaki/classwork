import os

def find(path, target_dir):
    try:
        os.chdir(path)
    except OSError:

        return

    current_dir = os.getcwd()

    for element in os.listdir("."):
        if os.path.isdir(element):
            if element == target_dir:
                print(os.path.join(current_dir, element))

            find(element, target_dir)

            os.chdir("..")


find("./tree", "python")
