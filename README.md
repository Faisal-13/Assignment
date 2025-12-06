# Assignment
📘 Count Letters – Python Command-Line Program

This is a simple Python command-line application that takes a word as an argument and returns how many letters it contains.
The program was created as part of a learning assignment to practice working with command-line arguments and Python basics inside Visual Studio Code.

🚀 How It Works

The program accepts one argument (a word) and prints the number of characters in that word.

Example:
python count_letters.py hello

Output:
The word 'hello' has 5 letters.

🧠 Code Explanation

The script uses the built-in sys module to read command-line arguments:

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


    
Key points:
-sys.argv stores the command-line arguments.

-sys.argv[0] → script name

-sys.argv[1] → the first argument (the word)

-len(word) counts the letters.

📌 Requirements
-Python 3.x

-Visual Studio Code

-Python extension for VS Code


📚 What I Learned
-How to run Python programs from the command line

-How to pass arguments using sys.argv

-How to use VS Code terminal

-Basic project structure and README create
