import sys

def main():
    if len(sys.argv) < 2:
        print("Please provide a word as an argument.")
        return
    
    word = sys.argv[1]
    length = len(word)

    print(f"The word '{word}' has {length} letters.")

if __name__ == "__main__":
    main()