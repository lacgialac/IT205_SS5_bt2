branch= int (input("nhap vao so chi nhanh: "))
calss_count = int(input("nhap vao so lop hoc cua moi chi nhanh: "))
total_students=0

for i in range (1, branch + 1):
    print( "chi nhanh ", i)
    for j in range(1, calss_count + 1):
        student=int(input(f"so hoc sinh lop {j}: "))
        total_students += student
    print(f"tong so hoc sinh cua chi nhanh {i} la: {total_students}")
    total_students=0
