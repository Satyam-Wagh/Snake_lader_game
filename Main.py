#next approch
import random
totleCells=100
class player:
    def __init__(self,name,cs=0):#cs=>current state
        self.name=name,
        self.cs=cs
        
    def getName(self):
        return self.name
    def setCurrentState(self,cs):
        self.cs=cs
        
    def getCurrentState(self):
        return self.cs

meaning={
    True:"lader",
    False:"snake"}
dice=range(1,7) #dice range 1=>6
def rollDice():
    return random.choice(dice)

def CheakLS(name,target):
    #this cheak lader or snake and adjust the target and return True=>"it got lader" False=>"it got snake or normal cell"
    global game_map
    result=False
    if target in game_map:
        #True =>player is on lader or snake
        result=game_map[target][0]#True or False
        target=game_map[target][1] # position to go
        print(f"{name} get {meaning[result]}")
    return result,target
            
p1=player("soham")
p2=player("Satyam")
priority=[p1,p2]
curren_player_idx=0
game_map={
    1:[True,38],
    4:[True,14],
    9:[True,31],
    21:[True,42],
    28:[True,84],
    51:[True,67],
    72:[True,91],
    80:[True,99],
    17:[False,7],
    54:[False,34],
    62:[False,19],
    64:[False,60],
    87:[False,36],
    93:[False,73],
    95:[False,75],
    98:[False,79],
}
while True:
    cp=priority[curren_player_idx] #cp=>current player
    name=cp.getName()[0]#get name of current player
    cs=cp.getCurrentState()#get current cell no.
    print(f"{name} is start to play at {cs}")
    roll=rollDice() #roll [1,2,3,4,5,6]
    target=cs+roll #calculate next position
    isRepate,nextCell=CheakLS(name,target)
    if nextCell>100:
        #cheak player is win
        print(f"Congratulations {name} You are the winner !!!")
        break
    cp.setCurrentState(nextCell) #set the current state of the player
    if isRepate:
        #True=> give next chance to same player becase it achive the lader
        curren_player_idx=curren_player_idx
    else:
        curren_player_idx=(curren_player_idx+1)%2