import tkinter # tk-interface (graphical user interface library)

def set_tile(row, column): # defining function
    global curr_player # if we change value of variable in function we need to declare them as global
    
    if (game_over):
        return
    
    if board[row][column]["text"] != "":
        # already taken spot and does nothing only if empty can we add x or o
        return 
    
    board[row][column].config(text=curr_player, background=color_cream) #mark the board
    
    if curr_player == playerO: #switch player
        curr_player = playerX
    else:
        curr_player = playerO
    
    label["text"] = curr_player+"'s turn"
    
    # check winner
    check_winner()
    
def check_winner():
    global turns, game_over
    turns += 1
    
    #horizontally, check 3 rows
    for row in range(3):
        if (board[row][0]["text"] == board[row][1]["text"] == board[row][2]["text"]
            and board[row][0]["text"] !=""):
            label.config(text=board[row][0]["text"]+" is the WINNER!!!🏆🎉🏆", foreground=color_purple)
            for column in range(3):
                board[row][column].config(foreground=color_purple, background=color_light_pink)
            
            game_over = True
            return
    #vertically, check 3 columns
    for column in range(3):
        if (board[0][column]["text"] == board[1][column]["text"] == board[2][column]["text"]
            and board[0][column]["text"] !=""):
            label.config(text=board[0][column]["text"]+" is the WIINER!!!🏆🎉🏆", foreground=color_purple)
            for row in range(3):
                board[row][column].config(foreground=color_purple, background=color_light_pink)
                            
            game_over = True
            return
        
    # diagonals
    if(board[0][0]["text"] == board[1][1]["text"] == board[2][2]["text"]
       and board[0][0]["text"] !=""):
        label.config(text=board[0][0]["text"]+" is the WINNER!!!🏆🎉🏆", foreground=color_purple)
        for i in range(3):
            board[i][i].config(foreground=color_purple, background=color_light_pink)
        game_over = True
        return
    
    # antidiagonally
    if(board[0][2]["text"] == board[1][1]["text"] == board[2][0]["text"]
        and board[0][2]["text"] !=""):
        label.config(text=board[0][2]["text"]+" is the WINNER!!!🏆🎉🏆", foreground=color_purple)
        board[0][2].config(foreground=color_purple, background=color_light_pink)
        board[1][1].config(foreground=color_purple, background=color_light_pink)
        board[2][0].config(foreground=color_purple, background=color_light_pink)
        game_over = True
        return
    
    #tie
    if (turns == 9):
        game_over = True
        label.config(text="It's a TIE!!!🤝💗🤝", foreground=color_purple)

def new_game():
    global turns, game_over
    
    turns = 0
    game_over = False
    
    label.config(text=curr_player+"'s turn🎀🎀🎀", foreground=color_blue)
    
    for row in range(3):
        for column in range(3): 
            board[row][column].config(text="", foreground=color_pink, background=color_white)
    
# game setup
playerX = 'X'
playerO = 'O'
curr_player = playerX # by default current player is X.
board = [[0, 0, 0],
         [0, 0, 0],
         [0, 0, 0]]

color_blue = "#0F3040"       # Light blue for O
color_pink = "#D27897"       # Light pink for X
color_purple = "#9556B3"     # Winner announcement
color_light_pink = '#FCE4EC' # Winning tile background
color_white = '#FFFDFD'      # White background
color_cream = "#F1ECE2"

turns = 0
game_over = False

# window setup
window = tkinter.Tk() # creates game window
window.title("'✨✨✨Sanjina's Tic Tac Toe✨✨✨'")
window.resizable(False, False) # this ensures user cannot change window size using mouse

frame = tkinter.Frame(window, background=color_blue, padx=3, pady=3) # means placing frame inside window
label = tkinter.Label(frame, text = curr_player+"'s turn🎀🎀🎀", font = ("Consolas", 20), background = color_white, foreground = color_blue)

label.grid(row = 0, column = 0, columnspan=3, sticky="we") # structures the label component and place it in our frame, columnspan and sticky helps expand label from west to east

for row in range(3):
    for column in range(3):
        board[row][column] = tkinter.Button(frame, text="", font=("Consolas", 50, "bold"),
                                            background=color_white, foreground=color_pink, width=4, height=1, # width and height not in pixels but in screen unit
                                            command=lambda row=row, column=column: set_tile(row, column)) # to ensure action happens when bottton is clicked so created function
        board[row][column].grid(row=row+1, column=column) # row+1 because index start at 0 but in row 0 we have label so shifting everything down
        
button = tkinter.Button(frame, text="🔄Restart Game", font=("Consolas", 20), background=color_white,
                        foreground=color_blue, command=new_game)
button.grid(row=4, column=0, columnspan=3, sticky="we")

frame.pack()

#center the window
window.update() # this will update the width and height of window
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width/2) - (window_height/2))
window_y = int((screen_height/2) - (window_height/2))

#format "(w)x(h)+(x)+(y)"
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

window.mainloop() # keeps window open until user clicks close
