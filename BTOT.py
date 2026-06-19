

def menu ():
        print("""==========Menu=========" 
        1.Hiển thị danh sách chuyến xe
        2.Khai báo chuyến xe mới
        3.Cập nhật giá vé
        4.Hủy chuyến xe khỏi lịch trình
        6.Thống kê trạng thái chuyến xe
        5.Tìm kiếm chuyến xe
        0.Thoát""")
def get_validate (prompt: str,input_type: str = 'str'):
        while True:
                input_trip = input(prompt)
                if not input_trip:
                        print("Không được để trống !")
                        continue
                if input_type == "int":
                    try:
                            value = int (input_trip)
                            if value <= 0:
                                    print("Dữ liệu không được là số âm! Nhập lại")
                                    continue
                            return value
                    except ValueError:
                            print("Dữ liệu không hợp lệ")
                            continue   
                return  input_trip                    
        
def status_check (empty_seats,total_seats ):
        if empty_seats == 0:
                return "Hết vé"
        rate_hot = (empty_seats / total_seats)*100
        if rate_hot < 15:
                return "Hút khách"
        elif 80 >= rate_hot >= 15:
                return "Bình thường"
        else:
                return "Ế khách"
        

def show_trip (car_trip):
        if not car_trip:
                print("Danh sách rỗng")
                return
        print("Thông báo chuyến xe")
        print(f"{"Mã CX":<5}  |  {"Tuyến đường":<10}  |  {"Giá":<10}  |  {"Tổng chỗ ngồi":<5}  |  {"Số chỗ trống":<5}  |  {"Lợi nhuận":<10}  |  {"Trạng thái":<5}" )
        for  value in car_trip:
                print(f"{value.get("id_CX"):<7} - {value.get("route"):<5} - {value.get("price"):<10} - {value.get("empty_seats"):<5} - {value.get("total_seats"):<5} - {value.get("revenue","None"):<5} - {value.get("status","None"):<5}")

def input_trip (car_trip):
        while True:
                input_idCX = get_validate("Nhập mã CX: ")
                for item in car_trip:
                        if input_idCX.lower() == item.get("id_CX").lower():
                                print("ID không được trùng")
                                break
                else:
                        break

        input_route = input("Nhập tuyến đường: ")
        input_price = get_validate("Nhập giá tiền vé: ","int")
        input_total_seats = get_validate("Nhập tổng số ghế: ","int")
        new_trip = {
                "id_CX":input_idCX,
                "route": input_route,
                "price": input_price,
                "total_seats": input_total_seats,
                "empty_seats":input_total_seats,
                "revenue": 0,
                "status": status_check( input_total_seats,input_total_seats)

        }
        car_trip.append(new_trip)
        print("Thêm chuyến xe thành công")

def update_ticket(car_trip):
        input_id_CX = get_validate("Nhập mã xe muốn đặt: ")
        input_tickets = get_validate("Nhập số vé muốn đặt","int")
        for item in car_trip:
                if input_id_CX.lower() == item.get("id_CX").lower():
                        if input_tickets > item.get("empty_seats"):
                                print("Số vé nhập không hợp lệ !")
                        elif input_tickets < 0:
                                print("Số vé nhập không hợp lệ !")
                        else:
                                total_seats_curr =item["total_seats"] 
                                item["revenue"] += (input_tickets * item["price"])
                                update_empty_seats = item["empty_seats"] - input_tickets 
                                item["status"] = status_check(update_empty_seats,total_seats_curr)
                                break
        else:
                print("Không tìm thấy id xe")

def cancel_book (car_trip):
        input_id_CX = get_validate("Nhập mã xe muốn hủy: ")
        for index,value in enumerate( car_trip):
                if input_id_CX.lower() == value.get("id_CX").lower():
                        select = input("""Bạn có chắc muốn xóa chuyến xe này khỏi lịch trình không? (Y/N)
                              1.Yes
                              2.No  
                              Hãy nhập lựa chọn: """)
                        if select == '1':
                                del car_trip[index]
                                print("Đã xóa thành công !")
                                break
                        else:
                                print("Xóa thất bại")
                                break
        else:
                print("Không tìm thấy id xe")

def found_car_trip (car_trip):
         input_found_route = get_validate("Nhập tuyến đường xe cần tìm: ")
         found_trip = []
         for item in car_trip:
                 if(input_found_route.lower() in item.get("route").lower()):
                         new_CX = {"id_CX":item.get("id_CX"),
                "route": item.get("route"),
                "price": item.get("price"),
                "total_seats": item.get("total_seats"),
                "empty_seats":item.get("empty_seats")}
                         found_trip.append(new_CX)
         if found_trip:
                 show_trip(found_trip)
         else:
                 print("Không tìm thấy tuyến đường yêu cầu xe")

def static_status(car_trip):
    if not car_trip:
        print("Danh sách chuyến xe trống, không có dữ liệu để thống kê!")
        return
        
    
    counter = {}
    
    for item in car_trip:
        status = item.get("status")
        
        # Nếu status chưa có trong dict, lấy 0 + 1. Nếu có rồi, lấy giá trị cũ + 1.
        counter[status] = counter.get(status, 0) + 1
            
    print("\n================ THỐNG KÊ TRẠNG THÁI ================")
    for key, value in counter.items():
        print(f"▪️ Số chuyến xe {key:<12}: {value} chuyến")
        
    print(f" Total: Quản lý tổng cộng {len(car_trip)} chuyến xe.")
    print("=====================================================")

def main ():
    car_trip = []
    while True:
        menu()
        choice = input("Nhập lựa chọn: ")
        match choice:
            case '1':
                     show_trip (car_trip)
            case '2':
                       input_trip (car_trip)
            case '3':
                        update_ticket(car_trip)
            case '4':
                        cancel_book (car_trip)
            case '5':
                        found_car_trip (car_trip)
            case '6':
                        static_status (car_trip)
            case '0':
                        print("Đã thoát khỏi chương trình !")
                        break
            case _:
                        print("Không hợp lệ !")

main()