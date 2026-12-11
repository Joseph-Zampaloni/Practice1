import random
import turtle

"""---------------------------------------------------------------- 

Name:        Joseph Zampaloni

Course:      CS 1430, Section 5, Fall 2026 

Purpose:     This program is designed to be an app that can effectively run a very simple version of blackjack

Input:       None 

Output:      Blackjack game that can be played by the user

----------------------------------------------------------------"""

############### 
# CONSTANTS
###############

CARD_VALUES_HEARTS = { #Card values
    '2 H': 2,
    '3 H': 3,
    '4 H': 4,
    '5 H': 5,
    '6 H': 6,
    '7 H': 7,
    '8 H': 8,
    '9 H': 9,
    '10 H': 10,
    'J H': 10,
    'Q H': 10,
    'K H': 10,
    'A H': 11
}

CARD_VALUES_DIAMONDS = { #Card values
    '2 D': 2,
    '3 D': 3,
    '4 D': 4,
    '5 D': 5,
    '6 D': 6,
    '7 D': 7,
    '8 D': 8,
    '9 D': 9,
    '10 D': 10,
    'J D': 10,
    'Q D': 10,
    'K D': 10,
    'A D': 11
}

CARD_VALUES_CLUBS = { #Card values
    '2 C': 2,
    '3 C': 3,
    '4 C': 4,
    '5 C': 5,
    '6 C': 6,
    '7 C': 7,
    '8 C': 8,
    '9 C': 9,
    '10 C': 10,
    'J C': 10,
    'Q C': 10,
    'K C': 10,
    'A C': 11
}

CARD_VALUES_SPADES = { #Card values
    '2 S': 2,
    '3 S': 3,
    '4 S': 4,
    '5 S': 5,
    '6 S': 6,
    '7 S': 7,
    '8 S': 8,
    '9 S': 9,
    '10 S': 10,
    'J S': 10,
    'Q S': 10,
    'K S': 10,
    'A S': 11
}


def main():
    start_game()


# MENUS:

def start_game():
    setup_interface()


#CARD FUNCTIONS:

def deal(numCards, player, deck):
    for n in range(numCards):
        card = deck.pop(random.randint(0, len(deck) - 1))  # Deal a random card from the deck
        player.append(card)
    return card


"""
Goals for program:
    Dealer
    Player
    Deck of cards
    Chips?
    Simple interface
    Turn system
        Turn 1 = player turn
        Turn 2 = dealer turn
Objects needed:
    Dealer
    Player
    Deck of cards
    Menu
Classes to create:
    Dealer
    Player
    Deck of cards
    Menu



"""




#DECK FUNCTIONS:

def create_deck():
    # Create a deck of cards by combining all suits
    deck = list(CARD_VALUES_HEARTS.keys()) + list(CARD_VALUES_DIAMONDS.keys()) + list(CARD_VALUES_CLUBS.keys()) + list(CARD_VALUES_SPADES.keys())
    random.shuffle(deck)
    return deck


#GAME FUNCTIONS:
#Includes: Starting a new game, turns, and the winner

screen = None
status_turtle = None
card_pens = []
action_buttons = []
start_button = None
quit_button = None
restart_button = None

deck = []
player_hand = []
dealer_hand = []
game_over = False


class InterfaceButton:
    def __init__(self, text, x, y, callback, fill_color="gold", text_color="black"):
        self.text = text
        self.fill_color = fill_color
        self.text_color = text_color

        self.pen = turtle.Turtle()
        self.pen.hideturtle()
        self.pen.shape("square")
        self.pen.shapesize(stretch_wid=1.7, stretch_len=5)
        self.pen.color(fill_color)
        self.pen.penup()
        self.pen.goto(x, y)

        self.label = turtle.Turtle()
        self.label.hideturtle()
        self.label.penup()
        self.label.goto(x, y - 8)
        self.label.color(text_color)

        self.pen.onclick(lambda click_x, click_y: callback())
        self.label.onclick(lambda click_x, click_y: callback())

    def show(self):
        self.pen.showturtle()
        self.label.showturtle()
        self.label.clear()
        self.label.write(self.text, align="center", font=("Arial", 14, "bold"))

    def hide(self):
        self.pen.hideturtle()
        self.label.clear()
        self.label.hideturtle()


def draw_static_text(text, x, y, size=18, color="white"):
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.penup()
    pen.goto(x, y)
    pen.color(color)
    pen.write(text, align="center", font=("Arial", size, "bold"))


def setup_interface():
    global screen, status_turtle, start_button, quit_button
    global hit_button, stand_button, restart_button

    screen = turtle.Screen()
    screen.title("Blackjack")
    screen.setup(width=900, height=700)
    screen.bgcolor("#166B3A")
    screen.tracer(0)

    draw_static_text("BLACKJACK", 0, 300, 28, "white")
    draw_static_text("Dealer", 0, 245, 18, "white")
    draw_static_text("Player", 0, -35, 18, "white")

    status_turtle = turtle.Turtle()
    status_turtle.hideturtle()
    status_turtle.penup()
    status_turtle.goto(0, -255)
    status_turtle.color("white")

    start_button = InterfaceButton("START", 0, -120, begin_game, "#E3B23C")
    quit_button = InterfaceButton("QUIT", 0, -210, quit_game, "#C84C4C", "white")
    hit_button = InterfaceButton("HIT", -150, -300, hit_action, "#E3B23C")
    stand_button = InterfaceButton("STAND", 150, -300, stand_action, "#E3B23C")
    restart_button = InterfaceButton("PLAY AGAIN", 0, -300, begin_game, "#E3B23C")

    hit_button.hide()
    stand_button.hide()
    restart_button.hide()
    start_button.show()
    quit_button.show()

    screen.update()
    screen.listen()
    screen.mainloop()


def quit_game():
    if screen is not None:
        screen.bye()


def begin_game():
    global deck, player_hand, dealer_hand, game_over

    deck = create_deck()
    player_hand = []
    dealer_hand = []
    game_over = False

    deal(2, player_hand, deck)
    deal(2, dealer_hand, deck)

    if start_button is not None:
        start_button.hide()
    if quit_button is not None:
        quit_button.hide()
    if restart_button is not None:
        restart_button.hide()

    hit_button.show()
    stand_button.show()

    set_status("Your turn")
    update_card_display(hide_dealer=True)


def hit_action():
    global game_over

    if game_over:
        return

    deal(1, player_hand, deck)
    player_value = calculate_hand_value(player_hand)
    update_card_display(hide_dealer=True)

    if player_value > 21:
        game_over = True
        hit_button.hide()
        stand_button.hide()
        restart_button.show()
        update_card_display(hide_dealer=False)
        set_status("Player busts! Dealer wins.")


def stand_action():
    global game_over

    if game_over:
        return

    hit_button.hide()
    stand_button.hide()

    while calculate_hand_value(dealer_hand) < 17:
        deal(1, dealer_hand, deck)
        update_card_display(hide_dealer=False)

    finish_game()


def finish_game():
    global game_over

    game_over = True
    player_value = calculate_hand_value(player_hand)
    dealer_value = calculate_hand_value(dealer_hand)

    update_card_display(hide_dealer=False)

    if player_value > 21:
        message = "Player busts! Dealer wins."
    elif dealer_value > 21:
        message = "Dealer busts! Player wins."
    elif player_value > dealer_value:
        message = "Player wins!"
    elif dealer_value > player_value:
        message = "Dealer wins!"
    else:
        message = "It's a tie!"

    set_status(message)
    restart_button.show()


def set_status(message):
    status_turtle.clear()
    status_turtle.write(message, align="center", font=("Arial", 18, "bold"))
    screen.update()


def clear_card_pens():
    global card_pens
    for pen in card_pens:
        pen.clear()
        pen.hideturtle()
    card_pens = []


def draw_card(card, x, y):
    global card_pens

    parts = card.split()
    rank = parts[0]
    suit = parts[1]
    suit_symbol = {"H": "♥", "D": "♦", "C": "♣", "S": "♠"}[suit]

    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    pen.penup()
    pen.goto(x - 45, y)
    pen.setheading(0)
    pen.pendown()
    pen.fillcolor("white")
    pen.begin_fill()
    for _ in range(2):
        pen.forward(90)
        pen.left(90)
        pen.forward(130)
        pen.left(90)
    pen.end_fill()
    pen.penup()

    pen.goto(x - 32, y + 95)
    pen.color("red" if suit in ("H", "D") else "black")
    pen.write(f"{rank}\n{suit_symbol}", align="left", font=("Arial", 16, "bold"))

    card_pens.append(pen)


def draw_card_back(x, y):
    global card_pens

    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    pen.penup()
    pen.goto(x - 45, y)
    pen.setheading(0)
    pen.pendown()
    pen.fillcolor("#D8D8D8")
    pen.begin_fill()
    for _ in range(2):
        pen.forward(90)
        pen.left(90)
        pen.forward(130)
        pen.left(90)
    pen.end_fill()
    pen.penup()
    pen.goto(x, y + 58)
    pen.color("#2F4F4F")
    pen.write("?", align="center", font=("Arial", 28, "bold"))

    card_pens.append(pen)


def update_card_display(hide_dealer=False):
    clear_card_pens()

    player_label_y = -35
    dealer_label_y = 245

    for index, card in enumerate(dealer_hand):
        x = (index - (len(dealer_hand) - 1) / 2) * 105
        if hide_dealer and index == 1:
            draw_card_back(x, 100)
        else:
            draw_card(card, x, 100)

    for index, card in enumerate(player_hand):
        x = (index - (len(player_hand) - 1) / 2) * 105
        draw_card(card, x, -180)

    value_pen = turtle.Turtle()
    value_pen.hideturtle()
    value_pen.penup()
    value_pen.color("white")

    value_pen.goto(0, player_label_y - 30)
    value_pen.write(f"Value: {calculate_hand_value(player_hand)}", align="center", font=("Arial", 16, "bold"))

    if hide_dealer:
        dealer_value_text = "Value: ?"
    else:
        dealer_value_text = f"Value: {calculate_hand_value(dealer_hand)}"
    value_pen.goto(0, dealer_label_y - 30)
    value_pen.write(dealer_value_text, align="center", font=("Arial", 16, "bold"))

    card_pens.append(value_pen)
    screen.update()


#TURN FUNCTIONS:
#Compatibility names for the original console turn functions.

def player_turn(deck_arg, player_hand_arg):
    hit_action()


def dealer_turn(deck_arg, dealer_hand_arg):
    stand_action()

#PLAYER FUNCTIONS:

def calculate_hand_value(hand):
    all_card_values = {}
    all_card_values.update(CARD_VALUES_HEARTS)
    all_card_values.update(CARD_VALUES_DIAMONDS)
    all_card_values.update(CARD_VALUES_CLUBS)
    all_card_values.update(CARD_VALUES_SPADES)

    total = sum(all_card_values.get(card, 0) for card in hand)

    aces = sum(1 for card in hand if card.startswith('A '))
    while total > 21 and aces:
        total -= 10
        aces -= 1

    return total




if __name__ == '__main__': 
    main()