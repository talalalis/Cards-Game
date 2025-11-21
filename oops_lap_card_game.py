class card:
    def __init__(self, number,colour):
        self.__colour=colour
        self.__number=number
    def GetNumber(self):
        return self.__number
    def GetColour(self):
        return self.__colour

class hand(card):
    def __init__(self,c1,c2,c3,c4,c5):
        self.__cards=[]
        self.__cards.append(c1)
        self.__cards.append(c2)
        self.__cards.append(c3)
        self.__cards.append(c4)
        self.__cards.append(c5)

        self.__FirstCard=0
        self.__NumberCards=5
    def GetCard(self, index):
        return self.__cards[index]



card1=card(1,'red')
card2=card(2,'red')
card3=card(3,'red')
card4=card(4,'red')
card5=card(5,'red')
card6=card(1,'blue')
card7=card(2,'blue')
card8=card(3,'blue')
card9=card(4,'blue')
card10=card(5,'blue')
card11=card(1,'yellow')
card12=card(2,'yellow')
card13=card(3,'yellow')
card14=card(4,'yellow')
card15=card(5,'yellow')

player1=hand(card1,card2, card3, card4, card11)
player2=hand(card12, card13, card14, card15, card6)



def CalculateValue(playhand):
    points=0
    for i in range(5):
        mycard = playhand.GetCard(i)
        if mycard.GetColour()=='red':
            points=points+5
            points=points+mycard.GetNumber()
        elif mycard.GetColour()=='blue':
            points=points+10
            points=points+mycard.GetNumber()
        else:
            points=points+15
            points=points+mycard.GetNumber()
    return points


p1_points=CalculateValue(player1)
p2_points=CalculateValue(player2)
if p1_points>p2_points:
    print('player 1 wins')
elif p2_points>p1_points:
    print('player 2 wins')
else:
    print('DRAW')
