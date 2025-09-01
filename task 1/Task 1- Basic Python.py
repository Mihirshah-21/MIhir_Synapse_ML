from itertools import combinations
Pokedex = {
"Pikachu": ("Electric",),
"Charizard": ("Fire", "Flying"),
"Lapras": ("Water", "Ice"),
"Machamp": ("Fighting",),
"Mewtwo": ("Psychic", "Fighting"),
"Hoopa": ("Psychic", "Ghost", "Dark"),
"Lugia": ("Psychic", "Flying", "Water"),
"Squirtle": ("Water",),
"Gengar": ("Ghost", "Poison"),
"Onix": ("Rock", "Ground")
}

def strongest (Pokedex,k):
    max_types =0 
    best =[]
    for i in combinations(Pokedex.keys(),k):
        answer  = set()
        for pokemon in i:
            answer.update(Pokedex[pokemon])
        if len(answer)>max_types:
            max_types = len(answer)
            best = [i]
        elif len(answer)==max_types :
            best.append(i)
        
    return max_types,best ,answer  
   
k = int(input())
max_types ,strongest_team ,give= strongest(Pokedex,k)

for i in strongest_team:
    print(i)
print (give)