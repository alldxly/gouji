import random
import itertools
pokedict = {
    '4': 4,
    '5': 5, '6': 6, '7': 7,
    '8': 8, '9': 9,
    '10': 10,'J': 11,
    'Q': 12,'K': 13,
    'A': 14,'2': 15,'X': 16,
    'D': 17, 'Y': 18,
    '3': 3,
}
def build_deck():
    """构建牌池：4 有 18 张，5~15 各 24 张，王各 6 张，3 不入池（发牌时单发）。"""
    allpoke = []
    for i in list(pokedict.keys()):
        if pokedict[i] == 3:
            continue
        if pokedict[i] == 4:
            allpoke.extend([i] * 18)
        if 4 < pokedict[i] < 16:
            allpoke.extend([i] * 24)
        if pokedict[i] > 15:
            allpoke.extend([i] * 6)
    return allpoke


def chushi(num, deck):
    """从共享牌池不放回抽取 num 张，并额外补一张 3、一张 4。"""
    pokelist = random.sample(deck, num)
    for card in pokelist:
        deck.remove(card)
    pokelist.extend(['3', '4'])
    return pokelist


def removeN(lst, value, n):
    for _ in range(n):
        lst.remove(value)


def replace2(values):
    if 15 in values:
        target = max((v for v in values if v < 15), default=None)
        if target is not None:
            return [target if v == 15 else v for v in values]
    return values


def randomPlay(common, two, wang,dianing,shao):

    playcards = []
    poolno3 = [c for c in common if c != 3]
    if not shao:
        if dianing and 4 in poolno3:
            target=4
            allsame = [c for c in poolno3 if c == target]
            playcards.extend(allsame[:len(allsame)])
            return playcards
        if random.randint(0, 1) == 1 and len(poolno3) > 0:
            target = random.choice(poolno3)
            allsame = [c for c in poolno3 if c == target]
            if target==4:
                playcards.extend(allsame[:len(allsame)])
                return playcards
            else:
                playcount = random.randint(1, len(allsame))
                playcards.extend(allsame[:playcount])
        if random.randint(0, 1) == 1 and len(two) > 0:
            count = random.randint(1, len(two))
            playcards.extend(random.sample(two, count))
        if random.randint(0, 1) == 1 and len(wang) > 0:
            count = random.randint(1, len(wang))
            combos = list(itertools.combinations(wang, count))
            playcards.extend(list(random.choice(combos)))

        if not playcards:
            if poolno3:
                target = poolno3[0]
                playcards.extend([c for c in poolno3 if c == target])
            elif len(two) > 0:
                playcards.append(two[0])
            elif len(wang) > 0:
                playcards.append(wang[0])
            elif len(common) > 0 and common[0] == 3:
                playcards.append(3)
    else:
        san = []
        for b in poolno3:
            if b < 15 and b not in san:
                san.append(b)
        if len(san)>1:
            target=san[0]
            allsame = [c for c in poolno3 if c == target]
            playcards.extend(allsame[:len(allsame)])
            playcards.append(wang[0])
        elif len(san)==1:
            playcards=poolno3+wang+two
        else:
            if wang:
                playcards=wang+two
            else:
                playcards.append(3)

    return playcards


def chupai(desk, curhand):
    targetlen = len(desk)
    targetmax = max(desk)
    if targetmax < 15:
        two_count = curhand.count(15)

        for rank in sorted({c for c in curhand if targetmax < c < 15}):
            cnt = curhand.count(rank)
            if cnt + two_count >= targetlen:
                use_rank = min(cnt, targetlen)
                use_two = targetlen - use_rank
                return [rank] * use_rank + [15] * use_two

        # 全 2 也能压普通牌
        if two_count >= targetlen:
            return [15] * targetlen
    for card in sorted(set(curhand)):
        if card==4 and curhand.count(card)!=1:
            continue
        if card > targetmax and card < 15:
            countinhand = curhand.count(card)
            if countinhand >= targetlen:
                return [card] * targetlen

    tempme = curhand.copy()
    tempd = desk.copy()
    playedcards = []
    while len(tempme) > 0 and len(tempd) > 0:
        zuixiao = 0
        for a in tempme:
            if a > tempd[-1]:
                if a>=15 or a in playedcards or len(playedcards)==0:
                    del tempd[-1]
                    zuixiao = a
                else:
                    continue
                break
        if zuixiao:
            tempme.remove(zuixiao)
            playedcards.append(zuixiao)
        else:
            if tempd[-1] < 16:
                return []
            elif tempd[-1] == 16:
                if tempme.count(16) >= 2:
                    del tempd[-1]
                    removeN(tempme, 16, 2)
                    playedcards.extend([16, 16])
                else:
                    return []
            elif tempd[-1] == 17:
                if tempme.count(17) >= 2:
                    del tempd[-1]
                    removeN(tempme, 17, 2)
                    playedcards.extend([17, 17])
                elif tempme.count(16) >= 3:
                    removeN(tempme, 16, 3)
                    del tempd[-1]
                    playedcards.extend([16, 16, 16])
                else:
                    return []
            else:
                if tempme.count(18) >= 2:
                    del tempd[-1]
                    removeN(tempme, 18, 2)
                    playedcards.extend([18, 18])
                elif tempme.count(17) >= 3:
                    removeN(tempme, 17, 3)
                    del tempd[-1]
                    playedcards.extend([17, 17, 17])
                else:
                    return []

    if len(tempd) == 0:
        return playedcards
    return []


def isGouji(cards):
    cardscop=cards.copy()
    cards=replace2(cards)
    if (sum(1 for a in cards if a >= 10) >= 5 or
            sum(1 for a in cards if a >= 11) >= 4 or
            sum(1 for a in cards if a >= 12) >= 3 or
            sum(1 for a in cards if a >= 13) >= 2 or
            sum(1 for a in cards if a >= 14) >= 2 or
            sum(1 for a in cards if a >= 15) >= 1):
        if (sum(1 for a in cardscop if 10 <= a < 15) >= 5 or
            sum(1 for a in cardscop if 11 <= a < 15) >= 4 or
            sum(1 for a in cardscop if 12 <= a < 15) >= 3 or
            sum(1 for a in cardscop if 13 <= a < 15) >= 2) and not any(a >= 15 for a in cardscop):
            dian,gouji=True,True
        else:
            dian,gouji=False,True
    else:
        dian,gouji=False,False
    return dian,gouji
def shao(desk,hand,s):
    handcop=hand.copy()
    deskcop=desk.copy()
    a=chupai(deskcop,handcop)
    for card in a:
        if card < 15:
            handcop.remove(card)
        elif card == 15:
            handcop.remove(card)
        else:
            handcop.remove(card)
    if a and 4 not in handcop:
        wang = 0
        san = []
        for a in handcop:
            if a > 15:
                wang += 1
        for b in handcop:
            if 4 < b < 15 and b not in san:
                san.append(b)
        if 15 in handcop and len(san)==0:
            san.append(15)
        if wang >= len(san):
            print(f'{s['number']}号满足烧牌条件，选择烧牌')
            return True

    return False
def guo(players,deskowner,desk,wutou,secondask):
    _,gouji=isGouji(desk)
    if wutou==None:
        if gouji:
            players[(deskowner+3)%6]['guo']=False
            return (deskowner+3)%6,False
        else:
            for i in range(6):
                s=players[(deskowner+i)%6]
                if not s['guo'] and s['number']!=deskowner:
                    return s['number'],secondask
            if secondask:
                players[(deskowner + 3) % 6]['guo'] = False
                return (deskowner+3)%6,False
            return deskowner,False
    else:
        if gouji:
            if wutou!=deskowner:
                if wutou in [(deskowner+1)%6,(deskowner+2)%6] and not players[wutou]['guo']:
                    return wutou,False
                else:
                    players[(deskowner + 3) % 6]['guo'] = False
                    return (deskowner+3)%6,False
            else:
                for i in [1,2,3,4,5]:
                    if not players[(deskowner+i)%6]['guo'] and not players[(deskowner+i)%6]['rank'] :
                        return (deskowner+i)%6,False
                return deskowner,False
        else:
            for i in [1,2,3,4,5]:
                if not players[(deskowner + i) % 6]['guo'] and not players[(deskowner+i)%6]['rank'] :
                    return (deskowner + i)%6,secondask
            if secondask:
                players[(deskowner + 3) % 6]['guo'] = False
                return (deskowner+3)%6,False
            return deskowner,False

def rang(players,p):
    ranged=[]
    if (4 not in players[(p['number']+1)%6]['common'] and not players[(p['number']+1)%6]['rank'] and not players[(p['number']+1)%6]['guo'] or players[(p['number']+1)%6]['wutou']) or (4 not in players[(p['number']+2)%6]['common'] and not players[(p['number']+2)%6]['rank']  and not players[(p['number']+2)%6]['guo'] or players[(p['number']+2)%6]['wutou']):
        for i in [players[(p['number']+1)%6],players[(p['number']+2)%6]]:
            if (4 not in i['common'] or i['wutou'] )and not i['rank'] and not i['guo'] :
                ranged.append(i['number'])
    if ranged:
        print(f'{p['number']}号玩家选择让牌,接下来询问{ranged[0]}号玩家')
    return ranged









