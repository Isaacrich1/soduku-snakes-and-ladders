import tkinter as tk
from tkinter import messagebox

puzzle = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

solution = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9]
]

root = tk.Tk()
root.title("Sudoku Game")
root.geometry("600x700")

cells = {}

def check_answers():
    correct = True
    for r in range(9):
        for c in range(9):
            entry = cells[(r, c)]
            val = entry.get()
            
            if entry['state'] == 'normal':
                entry.config(bg="white")
            
            if val == "":
                if entry['state'] == 'normal': entry.config(bg="#ffcccc")
                correct = False
                continue
                
            if int(val) == solution[r][c]:
                if entry['state'] == 'normal': entry.config(bg="#ccffcc")
            else:
                if entry['state'] == 'normal': entry.config(bg="#ffcccc")
                correct = False
                
    if correct:
        messagebox.showinfo("Result", "YOU WIN!")
    else:
        messagebox.showinfo("Result", "Some answers are wrong!")

for r in range(9):
    for c in range(9):
        e = tk.Entry(root, width=5, font=('Arial', 18), justify='center')
        e.grid(row=r, column=c, padx=1, pady=1, ipady=5)
        
        if puzzle[r][c] != 0:
            e.insert(0, str(puzzle[r][c]))
            e.config(state='disabled', disabledbackground="#e0e0e0", disabledforeground="black")
        
        cells[(r, c)] = e

btn = tk.Button(root, text="Check Answers", font=('Arial', 14), command=check_answers)
btn.grid(row=9, column=0, columnspan=9, pady=20)

root.mainloop()