import turtle;import random

class Dice:
    def __init__(self, color, dice):
        self.bob = turtle.Turtle()
        self.bob.hideturtle()
        self.color = color
        self.bob.color(self.color)
        self.dice = dice
        self.bob.speed(0.5)

    def draw_dice(self, line_width, x, y, size=100):
        self.bob.penup()
        self.bob.goto(x - size/2, y - size/2)
        self.bob.pendown()
        self.bob.begin_fill()
        self.bob.width(line_width)
        for i in range(4):
            self.bob.forward(size)
            self.bob.left(90)
        self.bob.end_fill()      
        spacing = size/4
        # Pip coordinates
        pips6 = [
            (x - spacing, y + spacing), (x + spacing, y + spacing), # Top
            (x - spacing, y),           (x + spacing, y),           # Middle
            (x - spacing, y - spacing), (x + spacing, y - spacing), # Bottom
        ]
        pips5 = [
            (x - spacing, y + spacing), (x + spacing, y + spacing), # Top
            (x, y),
            (x - spacing, y - spacing), (x + spacing, y - spacing),  # Bottom
        ]
        pips4 = [
            (x - spacing, y + spacing), (x + spacing, y + spacing), # Top
            (x - spacing, y - spacing), (x + spacing, y - spacing), # Bottom
        ]
        pips3 = [
            (x - spacing, y + spacing), # Top
            (x, y),
            (x + spacing, y - spacing), # Bottom
        ]
        pips2 = [
            (x - spacing, y + spacing), # Top
            (x + spacing, y - spacing), # Bottom
        ]
        pips1 = [
            (x, y)
        ]
        dice = [
             pips1,
             pips2,
             pips3,
             pips4,
             pips5,
             pips6
        ]

        for pip_x, pip_y in dice[self.dice-1]:
            #print(f"X for dot: {pip_x}, Y for dot: {pip_y}")
            self.bob.penup()
            self.bob.goto(pip_x, pip_y)
            self.bob.pendown()
            self.bob.color("white")
            self.bob.begin_fill()
            self.bob.dot(10)
            self.bob.end_fill()

        #print(f"X: {self.bob.xcor()}, Y: {self.bob.ycor()}")
        return self.bob

def main():
    screen = turtle.Screen()
    screen.setup(width=500,height=400,startx=0,starty=0)
    screen.title("TechnoCodes's Pig Dice Game 🎲")

    colors = ["red", "blue", "green", "yellow", "orange", "purple", "white", "pink"]
    
    garry = turtle.Turtle()
    garry.hideturtle()
    jeff = turtle.Turtle()
    top_y = (screen.window_height() / 2) - 100
    menu_dice1 = Dice("black", 6)
    menu_dice2 = Dice("red", 4)

    answer = None
    p1_turn = True
    p1_score = 0
    p2_score = 0
    turn_score = 0


    jeff.penup()
    jeff.goto(0,top_y)
    jeff.write("Welcome to Pig Dice Game!", align="center", font=("dev_font.ttf", 20, "bold"))
    jeff.hideturtle()
    menu_dice1.draw_dice(5, -100, 0)
    menu_dice2.draw_dice(5, 100, 0)
    answer = screen.textinput("Welcome to Pig Dice Game!", "Player 1 rolls first. Would you like to roll? [Y/N]: ")

    while p1_score < 50 and p2_score < 50:        
        if answer == "Y" or answer == "y":
            rand_dice1 = random.randint(1, 6)
            rand_dice2 = random.randint(1, 6)
            dice1 = Dice("blue", rand_dice1)
            dice1.draw_dice(5, -100, 0)
            dice2 = Dice("purple", rand_dice2)
            dice2.draw_dice(5, 100, 0)
            if (rand_dice1 == 1 and rand_dice2 == 1):
                if p1_turn == True:
                    p1_score -= p1_score
                    p1_turn = False
                elif p1_turn == False:
                    p2_score -= p2_score
                    p1_turn = True
                turn_score = 0

            elif ((rand_dice1 == 1 and rand_dice2 != 1) or (rand_dice1 != 1 and rand_dice2 == 1)):
                if p1_turn == True:
                    p1_score -= turn_score
                    p1_turn = False
                elif p1_turn == False:
                    p2_score -= turn_score
                    p1_turn = True
                turn_score = 0
            
            elif rand_dice1 == rand_dice2:
                if p1_turn == True:
                    p1_score += (rand_dice1 + rand_dice2) * 2
                elif p1_turn == False:
                    p2_score += (rand_dice1 + rand_dice2) * 2

            elif rand_dice1 != 1 and rand_dice2 != 1:
                turn_score += rand_dice1 + rand_dice2
                if p1_turn == True:
                    p1_score += rand_dice1 + rand_dice2
                elif p1_turn == False:
                    p2_score += rand_dice1 + rand_dice2

            if p1_score < 0:
                p1_score = 0
            if p2_score < 0:
                p2_score = 0

        elif answer == "N" or answer == "n":
            if p1_turn == True:
                p1_turn = False
            elif p1_turn == False:
                p1_turn = True
            turn_score = 0

        answer = None
        bottom_y = (screen.window_height() / 2) + 100
        jeff.clear()
        jeff.goto(0, -150)
        jeff.pendown()
        jeff.write("Player 1 Score: " + str(p1_score), align = "center", font=("dev_font.ttf", 20, "bold"))
        jeff.penup()
        jeff.goto(0, -200)
        jeff.pendown()
        jeff.write("Player 2 Score: " + str(p2_score), align = "center", font=("dev_font.ttf", 20, "bold"))
        jeff.hideturtle()
        jeff.penup()

        if p1_score < 50 and p2_score < 50:
            if p1_turn == True:
                garry.clear()
                garry.penup()
                garry.goto(0, 100)
                garry.pendown()
                garry.write("Player 1's turn.", align = "center", font=("dev_font.ttf", 25, "bold"))
                answer = screen.textinput("Player 1's turn.", "Would you like to roll player 1? [Y/N]: ")
            elif p1_turn == False:
                garry.clear()
                garry.penup()
                garry.goto(0, 100)
                garry.pendown()
                garry.write("Player 2's turn.", align = "center", font=("dev_font.ttf", 25, "bold"))
                answer = screen.textinput("Player 2's turn.", "Would you like to roll player 2? [Y/N]: ")
    else:
        jeff.clear();garry.clear()
        screen.title("Victory! 🥳")
        screen.bgcolor("black")
        current_color = random.choice(colors)
        garry.color(current_color)
        garry.penup()
        garry.goto(0, 100)
        if p1_score >= 50:
            garry.write("PLAYER 1 WINS!", align="center", font=("dev_font.ttf", 40, "bold"))
        elif p2_score >= 50:
            garry.write("PLAYER 2 WINS!", align="center", font=("dev_font.ttf", 40, "bold"))
    screen.mainloop()

main()
