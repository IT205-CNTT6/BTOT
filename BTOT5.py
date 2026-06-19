def get_validate (prompt: str, input_type: str = "str"):
    while True:
        user_input = input(prompt).strip()
        if not user_input:
            print("Không được để trống")
            continue
        if input_type == "float":
            try:
                value = float(user_input)
                if value < 0.0 or value > 10.0:
                    print("Nhập điểm là số dương và nằm trong khoảng 0 -> 10 ")
                    continue
                return value
            except ValueError:
                print("Nhập không hợp lệ !")
                continue
        return user_input
                
                


class Student:
    def __init__(self,id,name,theory_score,pratice_score,project_score):
        self.__id = id
        self.__name = name
        self.__theory_score = theory_score
        self.__pratice_score = pratice_score
        self.__project_score = project_score
        self.__final_score = 0
        self.__academic_rank = "Chưa phân hạng"
    @property
    def get_id(self):
        return self.__id
    @property
    def name(self):
        return self.__name
    @property
    def theory_score(self):
        return self.__theory_score
    @property
    def practice_score(self):
        return self.__pratice_score
    @property
    def project_score(self):
        return self.__project_score
    @property
    def final_score(self):
        return self.__final_score
    @property
    def academic_rank(self):
        return self.__academic_rank
    
    def update_info(self, name, theory, practice, project):
        self.__name = name
        self.__theory_score = theory
        self.__practice_score = practice
        self.__project_score = project
        self.calculate_final_score()
        self.classify_academic_rank()
    

    def calculate_final_score(self):
        self.__final_score = self.__theory_score*0.2 + self.__pratice_score*0.3 + self.__project_score*0.5
        return self.__final_score

    def classify_academic_rank (self):
        if self.__final_score < 5:
            self.__academic_rank ="yếu"
        elif 5 <= self.__final_score < 7:
            self.__academic_rank ="trung bình"
        elif 7 <= self.__final_score < 8.5:
            self.__academic_rank ="khá"
        else:
            self.__academic_rank ="giỏi"
    
class studentManager:
    def __init__(self):
        self.students : list[Student] = []
    
    def add_student (self):
        while True:
            id_std = get_validate("Nhập id sinh viên: ")
            for std in self.students:
                if(std.get_id == id_std ):
                    print("Mã sinh viên không được trùng !")
                    return
            else:
                break
        name_std = get_validate("Nhập tên sinh viên: ")
        theory_score = get_validate("Nhập điểm lí thuyết: ","float")
        practice_score = get_validate("Nhập điểm thực hành: ","float")
        project_score = get_validate("nhập điểm dự án: ","float")
        new_std = Student(id_std,name_std,theory_score,practice_score,project_score)
        new_std.calculate_final_score()
        new_std.classify_academic_rank()
        self.students.append(new_std)

    def show_std (self):
        if not self.students:
            print("Danh sách rỗng !")
            return
        print("Hiển thị sinh viên")
        print(f"{"ID":<5}  |  {"Tên SV":<15}  |  {"Điểm lí thuyết":<10}  |  {"Điểm thực hành":<10}  |  {"Điểm dự án":<10}  |  {"Điểm tổng kết":<10}  |  {"Phân loại":<15}")
        for std in self.students:
            print(f"{std.get_id:<5}  |  {std.name:<10}  |  {std.theory_score:<10}  |  {std.practice_score:<10}  |  {std.project_score:<10}  |  {std.final_score}  |  {std.academic_rank}")

    def update_std(self):
        if not self.students:
            print("Danh sách rỗng !")
            return
        std_id = get_validate("Nhập id cần cập nhật: ")
        for std in self.students:
            if(std.get_id.lower() == std_id.lower()):
                new_name = get_validate("Nhập tên sinh viên cập nhật: ")
                new_theory = get_validate("Nhập điểm lí thuyết mới: ","float")
                new_pratice = get_validate("Nhập điểm thực hành mới: ","float")
                new_project = get_validate("Nhập điểm dự án mới: ","float") 

                std.update_info(new_name,new_theory,new_pratice,new_project)
                print("Cập nhật thành công !")
                return
        else:
            print("Không  tìm thấy id sinh viên !")

    def del_std (self):
        if not self.students:
            print("Danh sách rỗng !")
            return
        std_id = get_validate("Nhập id cần cập nhật: ")
        for std in self.students:
            if(std.get_id.lower() == std_id.lower()):
                while True:
                    select = input("Nhập lựa chọn (Y/N): ").lower()
                    match select:
                        case 'y':
                            self.students.remove(std)
                            print("Xóa sinh viên thành công !")
                            return
                        case 'n':
                            print("Hủy bỏ việc xóa sinh viên !")
                            return
                        case _:
                            print("Nhập sai !")
        else:
            print("Không tìm thấy sinh viên !")

    def search_std (self):
        if not self.students:
            print("Danh sách rỗng !")
            return
        stu_name = get_validate("nhập Tên sinh viên cần tìm: ")
        list_student  = studentManager()
        for stu in self.students:
            if stu_name in stu.name:
                list_student.add_student(stu)
        list_student.show_std()
        if not list_student:
            print("không tìm thấy sinh viên phù hợp")

def main ():
    stdManager = studentManager()
    while True:
        print("""================ MENU ================
1. Hiển thị danh sách sinh viên
2. Thêm sinh viên mới
3. Cập nhật thông tin sinh viên
4. Xóa sinh viên
5. Tìm kiếm sinh viên theo tên
6. Thoát
=====================================
""")
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case '1':
                stdManager.show_std()
            case '2':
                stdManager.add_student()
            case '3':
                stdManager.update_std()
            case '4':
                stdManager.del_std()
            case '5':
                stdManager.search_std()
            case '6':
                print("Đã thoát chương trình")
                break
            case _:
                print("Nhập sai ! Vui lòng chọn từ 1 đến 6.")

if __name__ == "__main__":
    main()

            