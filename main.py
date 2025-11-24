import turtle
import pandas

screen = turtle.Screen()
screen.title("U.S. States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

data = pandas.read_csv("50_states.csv")
states = data.state.tolist()

correct = []

while len(correct) < 50:
    guess = screen.textinput(title=f"{len(correct)}/50 states correct", prompt="What's another state's name?")
    answer = guess.title()

    if answer == "Exit":
        missing = []
        for i in states:
            if i not in correct:
                missing.append(i)
        new_data = pandas.DataFrame(missing)
        new_data.to_csv("learn.csv")
        break

    if answer in states:
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data = data[data.state == answer]
        t.goto(state_data.x.item(), state_data.y.item())
        t.write(answer)
        correct.append(answer)
