# Nhập số lượng chi nhánh

# Lặp từng chi nhánh:

#     In tên chi nhánh

#     Lặp 2 lớp học:

#         Lặp đến khi nhập hợp lệ:

#             Nhập số học viên đi học

#             Nếu số học viên < 0:
#                 In lỗi
#                 Nhập lại

#             Ngược lại:
#                 Thoát vòng lặp

#         Nếu số học viên == 0:
#             In "Lớp vắng toàn bộ..."
#             Bỏ qua đánh giá

#         Ngược lại nếu số học viên >= 20:
#             In "Lớp học ổn định"

#         Ngược lại:
#             In "Lớp cần được nhắc nhở theo dõi"




branch_count = int(input("Nhập số lượng chi nhánh: "))

for i in range(branch_count):

    print("\nChi nhánh", i + 1)

    for j in range(1, 3):

        while True:

            student_count = int(input("Nhập số học viên đi học của lớp " + str(j) + ": "))

            if student_count < 0:
                print("Số học viên không hợp lệ. Nhập lại.")
            else:
                break

        if student_count == 0:
            print("Chi nhánh", i + 1, "- Lớp", j, ": Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")

        elif student_count >= 20:
            print("Chi nhánh", i + 1, "- Lớp", j, ": Lớp học ổn định")

        else:
            print("Chi nhánh", i + 1, "- Lớp", j, ": Lớp cần được nhắc nhở theo dõi")