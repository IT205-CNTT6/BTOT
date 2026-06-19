def menu ():
    print("""
==========Menu==========
1.Hiển thị danh sách
2.Thêm CT mới
3.Cập nhật CT
4.Xóa CT
5.Tim kiem CT
6.Thong ke
8.Thoat
""")

def get_validate (prompt:str,input_type: str = "str"):
    user_input = input(prompt)
    while True:
        if not user_input:
            print("Vui lòng không được để trống")
            continue
        if input_type == "int":
            try:
                value = int(user_input)
                if value < 0:
                    print("Nhập số nguyên dương")
                    continue
                return value
            except ValueError:
                print("Nhập không hợp lệ")
                continue
        if input_type == "match":
            try:
                value = int(user_input)
                if value < 0 or value > 50:
                    print("Số trận đấu chỉ nằm trong khoảng 0 đến 50")
                    continue
                return value
            except ValueError:
                print("Nhập không hợp lệ")
                continue
        return user_input
    

def show_player (players):
    print("Danh sách cầu thủ")
    print("="*75)
    print(f"{"ID":<7}  |  {"name":<10}  |  {"match":<5}   |  {"goal":<5}  |  {"assist":<5}  |  {"perform_score":<15}  | {"rank":<15}")
    for player in players:
        print(f"{player.get("id_CT") :<7}  |  {player.get("name"):<10}  |  {player.get("match"):<5}  | {player.get("goal"):<5}  |  {player.get("assist"):<5}  | {player.get("perform_score","Chưa tính toán"):<15}  |  {player.get("rank","Chưa tính toán"):<15}")
    print("="*75)

def rate_rank (perform_score):
    if perform_score < 15:
        return"Cần thanh lý"
    elif 15 <= perform_score < 30:
        return"Dự bị"
    elif 30 <= perform_score < 50:
        return"Trụ cột"
    else:
        return  "Siêu sao"
    
def add_player (players):
    while True:
        input_idCT = get_validate("Nhập id CT: ")
        for player in players:
            if input_idCT.lower() == player.get("id_CT").lower():
                print("ID đã tồn tại")
                break
        else:
            break
    input_name = get_validate("Nhập tên của CT: ")
    input_match = get_validate("Nhập số trận đấu: ","match")
    input_goal = get_validate("Nhập số bàn thắng: ","int")
    input_assist = get_validate("Nhập số bàn kiến tạo: ","int")
    perform_score = input_match + input_goal*3 + input_assist*2

    new_CT = {
        "id_CT" : input_idCT,
        "name" : input_name,
        "match": input_match,
        "goal" : input_goal,
        "assist" : input_assist,
        "perform_score": perform_score,
        "rank" : rate_rank(perform_score)}
    
    players.append(new_CT)

def update_player(players):
    input_idCT = get_validate("Nhập id CT cần cập nhật: ")
    for player in players:
        if(input_idCT.lower() == player.get("id_CT").lower()):
            player["match"] = get_validate("Cập nhật lại số trận: ","match")
            player["goal"] = get_validate("Cập nhật lại số bàn thắng: ","int")
            player["assist"] = get_validate("Cập nhật lại số kiến tạo: ","int")
            player["perform_score"] = player["match"] + player["goal"]*3+ player["assist"]*2
            player["rank"] = rate_rank(player["perform_score"])
            break

    else:
        print("Không tìm thấy id")

def cancel_player (players):
    input_idCT = get_validate("Nhập id CT cần cập nhật: ")
    for player in players:
        if(input_idCT.lower() == player.get("id_CT").lower()):
            while True:
                select = input("Bạn có chắc chắn muốn xóa không(Y/N): ")
                match select:
                    case 'Y':
                        players.remove(player)
                        print("Xóa thành công")
                        return
                    case 'y':
                        players.remove(player)
                        print("Xóa thành công")
                        return
                    case 'N':
                        print("Xóa thất bại")
                        return
                    case 'n':
                        print("Xóa thất bại")
                        return
                    case _ :
                        print("Nhâp sai !")
    else:
         print("Không tìm thấy id")

def search_player (players):
    input_find = get_validate("Nhập id CT cần cập nhật: ")
    found_players = []
    for player in players:
        if(input_find.lower() == player.get("id_CT").lower() or input_find.lower() in player.get("name").lower()):
            found_players.append(player)
    if not found_players:
        print("Không tìm thấy tên hoặc id CT")
    else:
        show_player(found_players)

def static_rank (players):
    rank_group = {}
    for player in players:
        rank = player.get("rank")
        rank_group[rank] = rank_group.get(rank,0)+1
    print("Thống kê phong độ CT")
    print("="*35)
    for key,value in rank_group.items():
        print(f"Phong độ {key:<5}: {value} người")
    print("="*35)

def main ():
    players = [{"id_CT": "CT001", "name": "Nguyên", "match": 10, "goal": 20, "assist": 40},
        {"id_CT": "CT002", "name": "Nhật Huy", "match": 10, "goal": 2, "assist": 6}]
    while True:
        menu()
        choice =  input("Nhap lua chon")
        match choice:
            case '1':
                show_player(players)
            case '2':
                add_player(players)
            case '3':
                update_player(players)
            case '4':
                cancel_player(players)
            case '5':
                search_player(players)
            case '6':
                static_rank (players)
            case '8':
                print("Đã thoát ra khỏi chương trình !")
                break
main()