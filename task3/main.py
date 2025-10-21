import sys
from pathlib import Path
from colorama import Fore


def main():
    if len(sys.argv) > 1:
        print_directory_content(Path(sys.argv[1]))
    else:
        print('Path not provided')    


def print_directory_content(path: Path, indent: int = 0):
    print(Fore.BLUE + "  " * indent + f"{path.name}/")

    for entry in path.iterdir():
        if entry.is_dir():
            print_directory_content(entry, indent + 1) 
        else:
            print(Fore.GREEN + "  " * (indent + 1) + entry.name)        


if __name__ == "__main__":
    main()
