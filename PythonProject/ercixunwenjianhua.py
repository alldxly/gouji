import function as f
# import io
# import sys
players = []
for i in range(6):
    team = 'A' if i % 2 == 0 else 'B'
    handval=[3]+[(5)]*5
    if i!=0 and i!=4:
        handval+=[9]*7
    if i==0:
        handval+=[8]*10
    else:
        handval+=[7]*9
    players.append({
        'number': i, 'team': team, 'oppose': (i + 3) % 6,
        'hand': handval, 'common': [c for c in handval if c < 15],
        'two': [c for c in handval if c == 15], 'wang': [c for c in handval if c > 15],
        'rank': None,
        'men': [],
        'mened': None,
        'wutou': False,
        'dian': False,
        'guo': False,
        'rang': False,
        'shao': '',
        'shaoed': [],
        'shaotimes':0,
    })
for p in players:
    print(f"{p['number']}号 ({p['team']}队) | 对头: {p['oppose']}号 | 手牌: {p['hand']}")
curidx=0
shao=False
desk=[]
lastcards=[]
dianing=False
wutou=None
secondask=False
for i in [1,2,3,5]:
    players[i]['guo']=True
while True:
    p = players[curidx]
    if not desk:
        played = f.randomPlay(p['common'], p['two'], p['wang'], dianing, shaoing)
        for card in played:
            if card < 15:
                p['hand'].remove(card)
            elif card == 15:
                p['two'].remove(card)
            else:
                p['wang'].remove(card)
        deskowner = p['number']
        desk = f.replace2(played)
        print(f"👉 {p['number']}号 出牌: {played}")
        curidx, secondask = f.guo(players, deskowner, desk, wutou, secondask)
    else:
        curhand = p['common'] + p['two'] + p['wang']
        played = f.chupai(desk, curhand)
        if played:
            for card in played:
                if card < 15:
                    p['hand'].remove(card)
                elif card == 15:
                    p['two'].remove(card)
                else:
                    p['wang'].remove(card)
            if players[p['oppose']]['guo']:
                secondask = True
            deskowner = p['number']
            desk = f.replace2(played)
            print(f"👉 {p['number']}号 管上了: {played}")
            curidx, secondask = f.guo(players, deskowner, desk, wutou, secondask)
        else:
            print(f"👉 {p['number']}号 管不上，过牌。")
            p['guo'] = True
            curidx, secondask = f.guo(players, deskowner, desk, wutou, secondask)
            if deskowner!=curidx:
                print(f'轮到{curidx}号')
            else:
                break


for p in players:
    print(f"{p['number']}号 ({p['team']}队) | 对头: {p['oppose']}号 | 手牌: {p['hand']}")