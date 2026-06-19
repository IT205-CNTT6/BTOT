def menu ():
    print("""========Menu========
    1. Hiển thị danh sách cầu thủ
    2. Tiếp nhận cầu thủ mới
    3. Cập nhật thông tin và chỉ số
    4. Xóa cầu thủ
    5. Tìm kiếm cầu thủ
    6. Thống kê phân loại phong độ
    8.Thoát chương trình
""")
def get_validate (prompt: str,input_type: str ="str"):
    while True:    
        input_player = input(prompt)
        if not input_player:
            print("Không được để trống")
            continue
        if input_type == "int":
            try:
                value = int(input_player)
                if value < 0:
                    print("Vui lòng nhập số nguyên dương")
                    continue
                return value
            except ValueError:
                print("Nhập không hợp lệ")
                continue
        if input_type == "match":
            try:
                value = int(input_player)
                if value < 0 or value > 50:
                    print("Dữ liệu phải nằm trong khoảng 0 đến 50")
                    continue
                return value
            except ValueError:
                print("Nhập data không hợp lệ")
                continue
        return input_player
def show_player (list_player):
    print("Danh sách các cầu thủ")
    print(f"{"id_CT":<5}  |  {"name":<10}  |  {"match":<5}  |  {"goal":<5}  |  {"assist":<5}  |  {"score_eff":<5}  |  {"status":<10}")
    print("="*30)
    for player in list_player:
        print(f"{player.get("id_CT"):<5}  |  {player.get("name"):<10}  |  {player.get("match"):<5}  |  {player.get("goal"):<5}  |  {player.get("assist"):<5}  |  {player.get("score_eff","Chưa tính toán"):<5}  |  {player.get("status","Chưa tính toán"):<10}")
    print("="*30)

def rate_status (score_eff):
    if score_eff < 15:
        return "Cần thanh lý"
    elif 15 <= score_eff <30:
        return "Dự bị chiến lược"
    elif 30 <= score_eff <50:
        return"Trụ cột đội bóng"
    else:
        return"Ngôi sao đẳng cấp"


def add_player(list_player):
    while True:
        input_idCT = get_validate("Nhập id CT: ")
        for player in list_player:
            if input_idCT.lower() == player.get("id_CT").lower():
                print("ID không được trùng")
                break
        else:
            break
    input_name = get_validate("Nhập tên CT: ")
    input_match = get_validate("Nhập số trận thi đấu: ","match")
    input_goal = get_validate("Nhập số bàn thắng: ","int")
    input_assist = get_validate("Nhập số kiến tạo: ","int")
    perform_player =input_assist*2 +input_goal*3+input_match
    new_player = {
        "id_CT": input_idCT,
        "name": input_name,
        "match":input_match,
        "goal":input_goal,
        "assist":input_assist,
        "score_eff":perform_player,
        "status": rate_status(perform_player)
    }
    list_player.append(new_player)

def update_player (list_player):
    input_idCT = get_validate("Nhập id CT cần cập nhật: ")
    for player in list_player:
        if(input_idCT.lower() == player.get("id_CT").lower()):
            player["match"] = get_validate("Nhập số trận CT: ","match")
            player["goal"] = get_validate("Nhập số trận CT: ","int")
            player["assist"] = get_validate("Nhập số trận CT: ","int")
            player["score_eff"] = player["match"] + player["assist"]*2 + player["goal"]*3
            player["status"] = rate_status(player["score_eff"])
            print("Cập nhật thành công !")
            break
    else:
        print("Không tìm thấy id !")

def cancel_player (list_player):
    input_idCT = get_validate("Nhập id CT cần cập nhật: ")
    for player in list_player:
        if(input_idCT.lower() == player.get("id_CT").lower()):
            while True:
                select = input("Bạn có chắc muốn xóa CT này không (Y/N): ")
                match select:
                        case  "Y" :
                            list_player.remove(player)
                            print("Xóa thành công !")
                            return
                        case "y":
                            list_player.remove(player)
                            print("Xóa thành công !")
                            return
                        case  "N":
                            print("Xóa thất bại !")
                            return
                        case "n":
                            print("Xóa thất bại !")
                            return
                        case _ :
                            print("Ban nhap sai !")
    else:
        print("Không tìm thấy cầu thủ")

def search_player (list_player):
    input_search = get_validate("Nhập id hoặc tên cầu thủ cần tìm: ")
    found_players = []
    for player in list_player:
        if(input_search.lower() == player.get("id_CT").lower() or input_search.lower() in player.get("name").lower()):
            found_players.append(player)
    if found_players:
        show_player(found_players)
    else:
        print("Không tìm thấy cầu thủ")        

def static_player (list_player):
    status_group={}
    for player in list_player:
        status = player.get("status")
        status_group[status] = status_group.get(status,0) + 1
    print("Thống kê phong độ cầu thủ")
    print("="*30)
    for key,value in status_group.items():
        print(f"Số cầu thủ {key:<5}: {value} người")
    print("="*30)

def main ():
    list_player = [
        {"id_CT": "CT001", "name": "Nguyên", "match": 10, "goal": 20, "assist": 40},
        {"id_CT": "CT002", "name": "Nhật Huy", "match": 10, "goal": 2, "assist": 6}
    ]
    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case '1':
                show_player (list_player)
            case '2':
                add_player(list_player)
            case '3':
                update_player(list_player)
            case '4':
                cancel_player(list_player)
            case '5':
                search_player(list_player)
            case '6':
                static_player(list_player)
            case '8':
                print("Đã thoát khỏi chương trình !")
                break
            case _:
                print("Nhập sai ,Vui lòng nhập lại")
main()