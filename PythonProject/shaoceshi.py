import function as f
# import io
# import sys
players = []
for i in range(6):
    team = 'A' if i % 2 == 0 else 'B'
    handval=[3]+[5]*5+[6]*6+[7]*7
    if i!=0 and i!=3:
        handval+=[14]*10
    elif i==0:
        handval+=[18]*20+[8]*7+[9]*4
    else:
        handval=[3]+[6]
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

# buf = io.StringIO()
# old_stdout = sys.stdout
# sys.stdout = buf
# try:
print("========== 游戏开始 ==========")
for p in players:
    print(f"{p['number']}号 ({p['team']}队) | 对头: {p['oppose']}号 | 手牌: {p['hand']}")
# finally:
# sys.stdout = old_stdout
# with open('jieguo.txt', 'w', encoding='utf-8') as g:
#     g.write(buf.getvalue())
# buf.close()

fallenHolder = 6

desk = []
lastcards = []
curidx = 0
passcount = 0
deskowner = None
shaoing = None
dianing = False
goujiing = False
shaoed = None
shaotimes=0
lastshaoing=None
lastshaoed=None
shao = False
rang = False
ranged = []
ranging = None

secondask = False

opporesult = False
rankcounter = 1
wutou = None  # 6人局第一次出完/被闷时赋值，进5人局后只读
# buf2 = io.StringIO()
# old_stdout = sys.stdout
# sys.stdout = buf2
# try:
while True:
    teamaaing = any(p['rank'] is None and p['mened'] is None for p in players if p['team'] == 'A')
    teambaing = any(p['rank'] is None and p['mened'] is None for p in players if p['team'] == 'B')
    activecount = sum(1 for x in players if x['rank'] is None and x['mened'] is None)
    if not teamaaing or not teambaing:

        print("\n========== 游戏结束 ==========")
        hassurvivors = any(p['rank'] is None and p['mened'] is None for p in players)
        if hassurvivors:
            lastnumber = None
            for p in players:
                if p['rank'] == rankcounter - 1 or fallenHolder + 1:
                    lastnumber = p['number']
                    break
            if lastnumber is not None:
                curr = (lastnumber + 1) % 6
                for _ in range(6):
                    target = players[curr]
                    if target['rank'] is None and target['mened'] is None:
                        target['rank'] = rankcounter
                        rankcounter += 1
                    curr = (curr + 1) % 6
        for p in players:
            if p['dian']:
                status = '开点成功'
            else:
                status = '开点失败'
            if p['shao']:
                status += f',烧了{p['shao']}号,烧*{p['shaotimes']}'
            if p['shaoed']:
                status += f',被{p['shaoed']}号烧'
            if p['mened'] is not None:
                status += f",被{p['mened']}号闷，第{p['rank']}名"
            elif p['rank'] is not None:
                status += f",第{p['rank']}名"
            else:
                status += ",数据异常（未分配名次）"
            print(f"{p['number']}号: {status}")
        break

    p = players[curidx]

    if p['rank'] is not None or p['mened'] is not None:
        curidx = (curidx + 1) % 6
        continue

    activecount = sum(1 for x in players if x['rank'] is None and x['mened'] is None)
    if passcount >= activecount - 1:
        desk = []
        curidx = deskowner
        passcount = 0
        deskowner = p['number']
        print(f'{curidx}号获得出牌权')
        for m in players:
            m['guo'], m['rang'] = False, False

    print(f"\n--- 轮到 {p['number']}号 ({p['team']}队) ---")
    if activecount == 6:
        if not desk:
            dianing, goujiing = f.isGouji(lastcards)
            played = f.randomPlay(p['common'], p['two'], p['wang'], dianing, shaoing)
            print(lastcards)
            lastcards = played
            if 4 in played:
                if dianing and not p['wutou']:
                    p['dian'] = True
                    print('开点成功')
                else:
                    p['dian'] = False
                    print('开点失败')
            for card in played:
                if card < 15:
                    p['common'].remove(card)
                elif card == 15:
                    p['two'].remove(card)
                else:
                    p['wang'].remove(card)
            deskowner = p['number']
            dianing, goujiing = f.isGouji(played)
            desk = f.replace2(played)
            if goujiing:
                if shaoing != None:
                    print(f'{shaoing}号玩家烧牌，出牌为{played}')
                else:
                    print(f"👉 {p['number']}号 出牌: {played} (够级牌！ {played})")
                    if dianing:
                        print('可开点')
                    else:
                        print('不可开点')
                for x in range(len(players)):
                    s = players[(p['number'] + x) % 6]
                    if s['number'] != p['oppose'] and s['number'] != p['number'] and not s['guo']:
                        hand = s['common'] + s['two'] + s['wang']
                        shao = f.shao(desk, hand, s)
                        if shao:
                            lastshaoing=shaoing
                            lastshaoed=shaoed
                            curidx = s['number']
                            shaoing = s['number']
                            shaoed = p['number']
                            if lastshaoing==shaoed and lastshaoed==shaoing:
                                shaotimes+=1
                            else:
                                shaotimes=1
                            a = (s['number'] - p['number']) % 6
                            for y in range(a):
                                t = players[(p['number'] + y) % 6]
                                if t['number'] != p['number']:
                                    t['guo'] = True
                            break
                        else:
                            if s['number'] in [(p['number'] + 1) % 6, (p['number'] + 2) % 6]:
                                s['guo'] = True
                if not shao and  shaoing==None:
                    curidx,secondask= f.guo(players, deskowner, desk, wutou, secondask)
                if shaoing != None and not shao:
                    shao = True
                    curidx = p['oppose']
            else:
                print(f"👉 {p['number']}号 出牌: {played}")
                curidx,secondask = f.guo(players, deskowner, desk, wutou, secondask)
        else:
            if deskowner == p['oppose']:
                ranged = f.rang(players, p)
                if ranged != []:
                    print(ranged)
                    curidx = ranged[0]
                    rang = True
                    ranging = p['number']
                    p['rang'] = True
                    continue
                else:
                    ranged = []
                    rang = False
                    ranging = None
            curhand = p['common'] + p['two'] + p['wang']
            if rang:
                _, goujiing = f.isGouji(lastcards)
                if goujiing:
                    shao = f.shao(desk, curhand, p)
                    if shao:
                        curidx = p['number']
                        shaoing = p['number']
                        shaoed = deskowner
                        continue
                    else:
                        print(f"👉 {p['number']}号 管不上，过牌。")
                        p['guo'] = True
                        if rang:
                            ranged.remove(p['number'])
                            if len(ranged) == 1:
                                curidx = ranged[0]
                                print(f'接着询问{ranged[0]}号')
                                continue
                            else:
                                curidx = ranging
                                print(f'{ranging}号重新获得出牌权')
                                continue

            played = f.chupai(desk, curhand)
            if played:
                if players[p['oppose']]['guo']:
                    secondask = True
                if rang:
                    if p['oppose'] != deskowner:
                        for c in players:
                            if c['rang'] == True:
                                c['rang'], c['guo'] = False, True
                    else:
                        p['rang'], p['guo'] = False, False
                    rang = False
                    ranged = []
                    ranging = None
                if shaoing != None:
                    if shaoing == p['number']:
                        shao=True
                        print(f'{shaoing}号玩家烧牌，出牌为{played}')
                    else:
                        print(f'{p['number']}号玩家解烧,出牌为{played}')
                        shao = False
                        shaoed = None
                        shaoing = None
                        shaotimes=0
                        lastshaoed=None
                        lastshaoing=None
                lastcards = played
                for card in played:
                    if card < 15 and card in p['common']:
                        p['common'].remove(card)
                    elif card == 15 and card in p['two']:
                        p['two'].remove(card)
                    elif card > 15 and card in p['wang']:
                        p['wang'].remove(card)
                deskowner = p['number']
                dianing, goujiing = f.isGouji(played)
                desk = f.replace2(played)
                if goujiing:
                    print(f"👉 {p['number']}号 出牌: {played} (够级牌！ {played})")
                    if dianing:
                        print('可开点')
                    else:
                        print('不可开点')
                    for x in range(len(players)):
                        s = players[(p['number'] + x) % 6]
                        if s['number'] != p['oppose'] and s['number'] != p['number'] and not s['guo']:
                            hand = s['common'] + s['two'] + s['wang']
                            shao = f.shao(desk, hand, s)
                            if shao:
                                lastshaoing = shaoing
                                lastshaoed = shaoed
                                curidx = s['number']
                                shaoing = s['number']
                                shaoed = p['number']
                                if lastshaoing == shaoed and lastshaoed == shaoing:
                                    shaotimes += 1
                                else:
                                    shaotimes = 1
                                a = (s['number'] - p['number']) % 6
                                for y in range(a):
                                    t = players[(p['number'] + y) % 6]
                                    if t['number'] != p['number']:
                                        t['guo'] = True
                                break
                            else:
                                if s['number'] in [(p['number'] + 1) % 6, (p['number'] + 2) % 6]:
                                    s['guo'] = True
                    if not shao and  shaoing ==None:
                        curidx,secondask = f.guo(players, deskowner, desk, wutou, secondask)
                    if shaoing != None and not shao:
                        shao = True
                        curidx = p['oppose']



                else:
                    print(f"👉 {p['number']}号 管上了: {played}")
                    curidx,secondask = f.guo(players, deskowner, desk, wutou, secondask)
            else:
                print(f"👉 {p['number']}号 管不上，过牌。")
                p['guo'] = True
                if rang:
                    ranged.remove(p['number'])
                    if len(ranged) == 1:
                        curidx = ranged[0]
                        print(f'接着询问{ranged[0]}号')
                        continue
                    else:
                        curidx = ranging
                        print(f'{ranging}号重新获得出牌权')
                        continue
                dianing, goujiing = f.isGouji(desk)
                curidx ,secondask= f.guo(players, deskowner, desk, wutou, secondask)
                if deskowner is not None and goujiing:
                    print(f"{deskowner}号获得出牌权。")
                    for n in players:
                        n['guo'], n['rang'] = False, False
                    desk = []
                    curidx = deskowner

                else:
                    curidx,secondask = f.guo(players, deskowner, desk, wutou, secondask)
                    if curidx == deskowner:
                        print(f"{deskowner}号获得出牌权。")
                        for n in players:
                            n['guo'], n['rang'] = False, False
                        desk=[]



    else:
        break

    # ===== 末尾结算：只处理还没排过名、没被闷过的人 =====
    for a in players:
        if a['rank'] is not None or a['mened'] is not None:
            continue
        if (len(a['common']) == 1 and a['common'][0] == 3
                and not a['two'] and not a['wang']
                and a['number'] != deskowner):
            if activecount == 6:
                a['rank'], a['mened'] = fallenHolder, deskowner
                fallenHolder -= 1
                b = players[a['oppose']]
                if b['rank'] is None and b['mened'] is None:
                    b['wutou'] = True
                    wutou = b['number']
                print(f"{a['number']}号被{deskowner}号闷，{b['number']}成为无头")
                if a['oppose'] == deskowner:
                    curidx = (deskowner + 1) % 6
                else:
                    dianing, goujiing = f.isGouji(lastcards)
                    if goujiing:
                        if wutou in [(deskowner + 1) % 6, (deskowner + 2) % 6]:
                            curidx = wutou
                        elif wutou in [(deskowner + 4) % 6, (deskowner + 5) % 6]:
                            curidx = (deskowner + 3) % 6
                    else:
                        curidx = (deskowner + 1) % 6


            else:
                a['rank'], a['mened'] = fallenHolder, deskowner
                fallenHolder -= 1
                print(f"{a['number']}号被{deskowner}号闷")
                curidx = (deskowner + 1) % 6

        if not a['common'] and not a['two'] and not a['wang']:
            a['rank'] = rankcounter
            rankcounter += 1
            if activecount == 6:
                b = players[a['oppose']]
                if b['rank'] is None and b['mened'] is None:
                    b['wutou'] = True
                    b['dian'] = False
                    print(f'{b['number']}无法开点')
                    wutou = b['number']
                if shaoing != None:
                    a['shao'] = shaoed
                    players[shaoed]['shaoed'] = a['number']
                    a['shaotimes']=shaotimes
                    print(f"{a['number']}号完成烧牌,烧*{shaotimes},{shaoed}号被烧,{b['number']}成为无头")
                    shao = False
                    shaoing = None
                    shaoed = None
                    shaotimes=0
                    lastshaoing=None
                    lastshaoed=None
                else:
                    print((f"{a['number']}号出完牌,{b['number']}成为无头"))
            elif activecount == 5:
                if shaoing != None:
                    a['shao'] = shaoed
                    players[shaoed]['shaoed'] = a['number']
                    a['shaotimes']=shaotimes
                    print(f"{a['number']}号完成烧牌,烧*{shaotimes},{shaoed}号被烧")
                    shao = False
                    shaoing = None
                    shaoed = None
                    shaotimes=0
                    lastshaoing=None
                    lastshaoed=None
                else:
                    print((f"{a['number']}号出完牌"))
                print('剩余玩家无法开点')
            else:
                print(f"{a['number']}号出完牌")

    print(f"桌面: {desk}")
    print(f"{p['number']}号剩余牌: 普通={p['common']}, 2={p['two']}, 王={p['wang']}")
    print("-" * 30)
# finally:
# sys.stdout = old_stdout
# with open('jieguo.txt', 'a', encoding='utf-8') as g:
#     g.write(buf2.getvalue())
# buf2.close()
