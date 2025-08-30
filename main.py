l=list(range(1,10))
for i in range(3):
    print(f'|{l[i*3+0]}|{l[i*3+1]}|{l[i*3+2]}|')
while True:
    player_X=int(input('Куда ты хочешь поставить X '))
    l[player_X-1]='X'
    for i in range(3):
        print(f'|{l[i*3+0]}|{l[i*3+1]}|{l[i*3+2]}|')



        '''проверка'''
    player_O=int(input('Куда ты хочешь поставить O '))
    l[player_O-1]='O'
    for i in range(3):
        print(f'|{l[i*3+0]}|{l[i*3+1]}|{l[i*3+2]}|')
    if (l[2]==l[5]==l[8]) or (l[0]==l[1]==l[2]):
        if l[2]=='X':
            print('Крестики победили!')
            break
        else:
            print('Нолики победили!')
            break 
    elif (l[0]==l[3]==l[6]) or (l[6]==l[7]==l[8]):
        if l[6]=='X':
            print('Крестики победили!')
            break
        else:
            print('Нолики победили!') 
            break
    elif (l[0]==l[4]==l[8]) or (l[3]==l[4]==l[5]) or (l[2]==l[4]==l[6]) or (l[1]==l[4]==l[7]):
        if l[4]=='X':
            print('Крестики победили!')
            break
        else:
            print('Нолики победили!')
            break
    else:
        for i in l:
            if i!='X' and i!='O':
                break
        else:        
            print('К сожалению ничья!')
            break
