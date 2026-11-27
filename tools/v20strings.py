# v2.0 새 문구 (ko, en, ja, zh, th, vi) — 🎰 늑대 슬롯머신 · 🧱 늑대 젠가 · 🃏 늑대 짝 맞추기 · ⚖️ 늑대 균형 잡기
# 사용: python3 tools/v20strings.py → python3 tools/gen_web_i18n.py → python3 tools/gen_dual.py
S = {
 'turnN': ('fn', '(Int) -> String', ['{ "👆 ${it}번 차례" }', '{ "👆 Player $it\'s turn" }', '{ "👆 ${it}番の番" }', '{ "👆 轮到${it}号" }', '{ "👆 ตาคนที่ $it" }', '{ "👆 Lượt người số $it" }']),
 # 🎰 늑대 슬롯머신 (🍀 운빨)
 'slTitle': ['늑대 슬롯머신', 'Wolf Slots', 'オオカミスロット', '狼老虎机', 'สล็อตหมาป่า', 'Máy quay sói'],
 'slSub': ['레버를 당겨라! 💀 나오면 벌칙', 'Pull the lever! 💀 = penalty', 'レバーを引け！💀が出たら罰ゲーム', '拉下拉杆！出现💀就受罚', 'ดึงคันโยก! ออก 💀 โดนทำโทษ', 'Kéo cần! Ra 💀 là bị phạt'],
 'slDesc': ['한 사람씩 레버를 당겨요 (화면 아무 데나 눌러도 돼요). 그림 3개가 하나씩 멈춰요!\n💀 해골이 하나라도 나오면 → 벌칙\n🐺 늑대 3개 → 🙌 다 같이 벌칙\n같은 그림 3개 → 👉 벌칙 받을 사람 지목\n나머지 → ✅ 통과, 다음 사람에게 👉',
            'Take turns pulling the lever (or tap anywhere). The 3 reels stop one by one!\nAny 💀 skull → penalty\n🐺🐺🐺 three wolves → 🙌 everyone gets a penalty\nThree of a kind → 👉 pick who gets the penalty\nAnything else → ✅ safe, pass it on 👉',
            '1人ずつレバーを引きます（画面のどこを押してもOK）。絵が3つ順番に止まります！\n💀が1つでも出たら → 罰ゲーム\n🐺が3つ → 🙌 みんなで罰ゲーム\n同じ絵が3つ → 👉 罰ゲームの人を指名\nそれ以外 → ✅ セーフ、次の人へ 👉',
            '每人轮流拉下拉杆（点屏幕任意位置也行）。3个图案会依次停下！\n出现任何一个💀 → 受罚\n3个🐺 → 🙌 大家一起受罚\n3个相同图案 → 👉 指定一个人受罚\n其他 → ✅ 过关，交给下一个人 👉',
            'ผลัดกันดึงคันโยก (แตะตรงไหนก็ได้) รูป 3 ช่องจะหยุดทีละช่อง!\nมี 💀 แม้แต่อันเดียว → โดนทำโทษ\n🐺 3 ตัว → 🙌 โดนทำโทษทุกคน\nรูปเหมือนกัน 3 อัน → 👉 ชี้คนที่จะโดนทำโทษ\nนอกนั้น → ✅ รอด ส่งต่อคนถัดไป 👉',
            'Lần lượt kéo cần (chạm chỗ nào cũng được). 3 ô hình sẽ dừng từng ô một!\nCó 💀 dù chỉ một → bị phạt\n🐺 3 con → 🙌 cả nhóm bị phạt\n3 hình giống nhau → 👉 chỉ định người bị phạt\nCòn lại → ✅ thoát, chuyển cho người kế 👉'],
 'slPass': ['✅ 통과', '✅ Safe', '✅ セーフ', '✅ 过关', '✅ รอด', '✅ Thoát'],
 'slAll': ['🙌 다 같이 벌칙!', '🙌 Everyone — penalty!', '🙌 みんなで罰ゲーム！', '🙌 大家一起受罚！', '🙌 ทุกคนโดนทำโทษ!', '🙌 Cả nhóm bị phạt!'],
 'slPick': ['👉 지목!', '👉 Pick someone!', '👉 指名！', '👉 指定一个人！', '👉 ชี้คน!', '👉 Chỉ định!'],
 # 🧱 늑대 젠가 (⚡ 순발력)
 'jgTitle': ['늑대 젠가', 'Wolf Jenga', 'オオカミジェンガ', '狼叠叠乐', 'เจงก้าหมาป่า', 'Jenga sói'],
 'jgSub': ['블록을 빼다 무너뜨리면 벌칙', 'Topple the tower = penalty', '崩したら罰ゲーム', '把塔弄倒就受罚', 'ทำหอถล่ม โดนทำโทษ', 'Làm đổ tháp là bị phạt'],
 'jgDesc': ['블록을 하나 눌러서 빼요. 뺀 블록은 맨 위에 올라가요.\n빼면 뺄수록 탑이 흔들흔들~ 가장자리 블록이 더 위험해요! (맨 위 줄은 못 빼요)\n한 번 빼면 폰을 다음 사람에게 👉\n탑을 무너뜨린 사람이 💀 벌칙!',
            'Tap a block to pull it out. It goes on top of the tower.\nThe more you pull, the more it wobbles — side blocks are riskier! (Not from the top row)\nAfter your pull, pass the phone 👉\nWhoever topples the tower gets a 💀 penalty!',
            'ブロックを1つタップして抜きます。抜いたブロックはてっぺんに乗ります。\n抜くほどタワーがグラグラ～ 端のブロックほど危険！（一番上の段は抜けません）\n1回抜いたら次の人へ 👉\nタワーを崩した人が 💀 罰ゲーム！',
            '点一块积木把它抽出来，抽出的积木会放到最上面。\n抽得越多塔越摇晃～ 边上的积木更危险！（最上面一层不能抽）\n抽完把手机交给下一个人 👉\n把塔弄倒的人 💀 受罚！',
            'แตะบล็อกเพื่อดึงออก บล็อกที่ดึงจะไปวางบนสุด\nยิ่งดึงหอยิ่งโยก บล็อกริมเสี่ยงกว่า! (แถวบนสุดดึงไม่ได้)\nดึงเสร็จส่งมือถือให้คนถัดไป 👉\nใครทำหอถล่ม 💀 โดนทำโทษ!',
            'Chạm vào một khối để rút ra. Khối rút ra sẽ đặt lên đỉnh tháp.\nRút càng nhiều tháp càng lắc — khối ở rìa nguy hiểm hơn! (Không rút hàng trên cùng)\nRút xong chuyển điện thoại cho người kế 👉\nAi làm đổ tháp sẽ 💀 bị phạt!'],
 # 🃏 늑대 짝 맞추기 (⚔️ 대결)
 'mmTitle': ['늑대 짝 맞추기', 'Wolf Memory', 'オオカミ神経衰弱', '狼狼配对', 'จับคู่หมาป่า', 'Lật hình sói'],
 'mmSub': ['같은 늑대 2장을 찾아라!', 'Find the matching wolves!', '同じオオカミを2枚見つけろ！', '找出两张一样的狼！', 'หาหมาป่าที่เหมือนกัน 2 ใบ!', 'Tìm 2 con sói giống nhau!'],
 'mmDesc': ['카드를 2장씩 뒤집어서 같은 늑대를 찾아요.\n맞히면 1점 + 한 번 더! 틀리면 다음 사람 👉\n카드가 다 없어지면 끝! 점수가 제일 낮은 사람이 💀 벌칙',
            'Flip 2 cards at a time to find the same wolf.\nMatch = 1 point + go again! Miss = next player 👉\nWhen all cards are gone, the lowest score gets a 💀 penalty',
            'カードを2枚ずつめくって同じオオカミを探します。\n当たれば1点＋もう1回！外れたら次の人 👉\nカードがなくなったら終わり！点数が一番低い人が 💀 罰ゲーム',
            '每次翻两张牌，找出一样的狼。\n配对成功得1分＋再翻一次！没配上就换下一个人 👉\n牌全部翻完就结束！分数最低的人 💀 受罚',
            'เปิดการ์ดทีละ 2 ใบ หาหมาป่าที่เหมือนกัน\nตรงกัน = 1 แต้ม + เล่นต่อ! ไม่ตรง = คนถัดไป 👉\nการ์ดหมดก็จบ! คนที่แต้มน้อยสุด 💀 โดนทำโทษ',
            'Lật 2 lá mỗi lần để tìm 2 con sói giống nhau.\nĐúng = 1 điểm + lật tiếp! Sai = người kế 👉\nHết bài là xong! Ai ít điểm nhất sẽ 💀 bị phạt'],
 'mmPairs': ['카드 쌍 수', 'Pairs', 'ペアの数', '配对数', 'จำนวนคู่', 'Số cặp'],
 # ⚖️ 늑대 균형 잡기 (⚡ 순발력)
 'bbTitle': ['늑대 균형 잡기', 'Wolf Balance', 'オオカミバランス', '狼平衡', 'ทรงตัวหมาป่า', 'Giữ thăng bằng sói'],
 'bbSub': ['폰을 기울여 늑대를 접시 위에!', 'Tilt to keep the wolf on the plate!', '傾けてオオカミをお皿の上に！', '倾斜手机，让狼留在盘子上！', 'เอียงมือถือให้หมาป่าอยู่บนจาน!', 'Nghiêng điện thoại giữ sói trên đĩa!'],
 'bbDesc': ['폰을 평평하게 들고 살살 기울여서 늑대가 접시에서 떨어지지 않게 해요.\n버티다가 "👉 넘겨!"가 뜨면 폰을 다음 사람에게 (갈수록 접시가 작아지고 바람이 불어요 🌬️)\n늑대를 떨어뜨린 사람이 💀 벌칙!\n(PC는 마우스를 움직여서 기울여요)',
            'Hold the phone flat and tilt gently to keep the wolf on the plate.\nWhen "👉 Pass!" shows, hand the phone on (the plate shrinks and wind blows 🌬️)\nWhoever drops the wolf gets a 💀 penalty!\n(On PC, move the mouse to tilt)',
            'スマホを平らに持ってそっと傾け、オオカミをお皿から落とさないように。\n「👉 次へ！」が出たらスマホを次の人へ（だんだんお皿が小さくなって風も吹く 🌬️）\nオオカミを落とした人が 💀 罰ゲーム！\n（PCはマウスで傾けます）',
            '把手机放平，轻轻倾斜，别让狼从盘子上掉下去。\n出现"👉 传！"就把手机交给下一个人（盘子越来越小，还会刮风 🌬️）\n让狼掉下去的人 💀 受罚！\n（电脑用鼠标倾斜）',
            'ถือมือถือให้ราบแล้วเอียงเบาๆ อย่าให้หมาป่าตกจาน\nพอขึ้น "👉 ส่งต่อ!" ให้ส่งมือถือให้คนถัดไป (จานเล็กลงเรื่อยๆ และมีลม 🌬️)\nใครทำหมาป่าตก 💀 โดนทำโทษ!\n(บน PC ขยับเมาส์เพื่อเอียง)',
            'Cầm điện thoại thẳng và nghiêng nhẹ để sói không rơi khỏi đĩa.\nKhi hiện "👉 Chuyền!" thì đưa máy cho người kế (đĩa nhỏ dần và có gió 🌬️)\nAi làm rơi sói sẽ 💀 bị phạt!\n(Trên PC, di chuột để nghiêng)'],
 'bbPass': ['👉 넘겨!', '👉 Pass!', '👉 次へ！', '👉 传！', '👉 ส่งต่อ!', '👉 Chuyền!'],
 'bbHold': ('fn', '(Int) -> String', ['{ "✋ ${it}번, 버텨!" }', '{ "✋ Player $it, hold it!" }', '{ "✋ ${it}番、がんばれ！" }', '{ "✋ ${it}号，稳住！" }', '{ "✋ คนที่ $it อดทน!" }', '{ "✋ Người số $it, giữ vững!" }']),
 'bbNoSensor': ['📱 기울기 센서를 쓸 수 없어서 손가락으로 기울여요', '📱 No tilt sensor — drag with your finger', '📱 傾きセンサーが使えないので指で傾けます', '📱 无法使用倾斜感应，用手指拖动', '📱 ใช้เซ็นเซอร์เอียงไม่ได้ ใช้นิ้วลากแทน', '📱 Không có cảm biến nghiêng — kéo bằng ngón tay'],
}
# 메뉴 설명 줄에 이름 붙이기: (위치, 6개 언어 이름)
MENU = {
 'menuLuckSub': ('beforeLast', ['늑대 슬롯머신', 'Wolf Slots', 'オオカミスロット', '狼老虎机', 'สล็อตหมาป่า', 'Máy quay sói']),
 'menuQuickSub': ('end', ['늑대 젠가', 'Wolf Jenga', 'オオカミジェンガ', '狼叠叠乐', 'เจงก้าหมาป่า', 'Jenga sói']),
 'menuBattleSub': ('end', ['늑대 짝 맞추기', 'Wolf Memory', 'オオカミ神経衰弱', '狼狼配对', 'จับคู่หมาป่า', 'Lật hình sói']),
}
MENU2 = {'menuQuickSub': ('end', ['늑대 균형 잡기', 'Wolf Balance', 'オオカミバランス', '狼平衡', 'ทรงตัวหมาป่า', 'Giữ thăng bằng sói'])}
if __name__ == '__main__':
    import json, re
    P = 'app/src/main/java/com/wolfgames/app/i18n/Strings.kt'
    src = open(P, encoding='utf-8').read()
    LANGS = ['Ko', 'En', 'Ja', 'Zh', 'Th', 'Vi']
    kq = lambda v: json.dumps(v, ensure_ascii=False).replace('$', '\\$')
    for k, v in S.items():
        assert len(v[2] if isinstance(v, tuple) else v) == 6, k
    decl = ''.join(f'    lateinit var {k}: {v[1] if isinstance(v, tuple) else "String"}\n' for k, v in S.items() if f'lateinit var {k}:' not in src)
    i = src.index('\n}\n', src.index('class Strings {')); src = src[:i + 1] + decl + src[i + 1:]
    for li, L in enumerate(LANGS):
        head = f'val {L}Strings = Strings().apply {{'
        st = src.index(head); en = src.index('\n}\n', st); body = src[st:en]; add = ''
        for k, v in S.items():
            if re.search(rf'^    {k} = ', body, re.M): continue
            add += f'    {k} = {v[2][li] if isinstance(v, tuple) else kq(v[li])}\n'
        for k, (where, names) in MENU.items():
            m = re.search(rf'^    {k} = "(.*)"$', body, re.M); assert m, k
            items = m.group(1).split(' · ')
            if names[li] not in items:
                if where == 'beforeLast': items.insert(len(items) - 1, names[li])
                else: items.append(names[li])
            body = body[:m.start()] + f'    {k} = "' + ' · '.join(items) + '"' + body[m.end():]
        src = src[:st] + body + ('\n' + add.rstrip('\n') if add else '') + src[en:]
    open(P, 'w', encoding='utf-8').write(src); print('ok', len(S))
    if MENU2:
        MENU = MENU2; MENU2 = None; S = {}
        src = open(P, encoding='utf-8').read()
        for li, L in enumerate(LANGS):
            head = f'val {L}Strings = Strings().apply {{'
            st = src.index(head); en = src.index('\n}\n', st); body = src[st:en]
            for k, (where, names) in MENU.items():
                m = re.search(rf'^    {k} = "(.*)"$', body, re.M); items = m.group(1).split(' · ')
                if names[li] not in items: items.append(names[li])
                body = body[:m.start()] + f'    {k} = "' + ' · '.join(items) + '"' + body[m.end():]
            src = src[:st] + body + src[en:]
        open(P, 'w', encoding='utf-8').write(src)
