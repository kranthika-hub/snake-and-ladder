import tkinter as tk
import random

root = tk.Tk()
root.title("Snake and Ladder")
root.geometry("520x600")

canvas = tk.Canvas(root, width=500, height=500)
canvas.pack()

# Draw board
size = 50
num = 1
for row in range(9,-1,-1):
    for col in range(10):
        x1 = col * size
        y1 = row * size
        x2 = x1 + size
        y2 = y1 + size
        canvas.create_rectangle(x1,y1,x2,y2)
        canvas.create_text(x1+25,y1+25,text=str(num))
        num += 1

# snakes and ladders
snakes = {16:6, 48:30, 62:19, 88:24, 95:56}
ladders = {2:38, 7:14, 8:31, 15:26, 21:42, 28:84}

player_pos = 1

player = canvas.create_oval(5,455,45,495, fill="red")

def move_player():
    global player_pos
    dice = random.randint(1,6)
    label.config(text="Dice: "+str(dice))
    
    player_pos += dice

    if player_pos in snakes:
        player_pos = snakes[player_pos]
        
    if player_pos in ladders:
        player_pos = ladders[player_pos]

    row = 9 - ((player_pos-1)//10)
    col = (player_pos-1)%10
    
    x = col*50+5
    y = row*50+5
    
    canvas.coords(player,x,y,x+40,y+40)

    if player_pos >= 100:
        label.config(text="You Win!")

button = tk.Button(root,text="Roll Dice",command=move_player)
button.pack(pady=10)

label = tk.Label(root,text="Dice:")
label.pack()

root.mainloop()
