import datetime

patient_name = input("Tên bệnh nhân : ")
year_of_birth = int(input("Năm sinh : "))
days_sick = int(input("Số ngày ốm : "))
body_temperature = float(input("Nhiệt độ cơ thể : "))
base_costs = float(input("Chi phí khám : "))
health_status = ""
priority =""
# Lấy năm hiện tại
current_year = datetime.datetime.now().year

is_valid = True;

if not  patient_name :
    print("Tên không được để trống")
    is_valid = False
elif not (1900 < year_of_birth < current_year) : 
    print("Năm sinh không hợp lệ")
    is_valid = False
elif days_sick < 0 :
    print("Số ngày bệnh phải lơn hơn 0 ")
    is_valid = False
elif  not (30 < body_temperature< 45 ):
    print("Nhiệt độ cơ thể phải trong khoảng 30 -> 45")
    is_valid = False
elif base_costs < 0:
    print("Chi phí khám phải >0 ") 


if not  is_valid : 
    print("Kết thúc chương trình")
else :
    age = current_year - year_of_birth
    # tính ttongr tiền
    total_costs = base_costs*0.1 + base_costs
    
    # đánh giá trạng thái
    if body_temperature > 38 and days_sick > 3 :
        health_status ="Nguy hiểm" 
    elif body_temperature >38:
        health_status = "Sốt cao"
    elif body_temperature > 37.5:
        health_status = "Sốt nhẹ"
    else:
        health_status = "Bình thường"
        
    
    # đánh giá mức độ
    if health_status == "Nguy hiểm":
       if age > 60 : 
           priority = "Cấp cứu"
       else :
           priority = "Ưu tiên cao"
    else :
        priority="Bình thường"
        
    # Đánh giá chi phí 
        fee_level= "Cao" if total_costs > 500000 else "Thấp"
    
    # Két quả 
    print("\n--- KẾT QUẢ ---")

    print("Tên:", patient_name)
    print("Tuổi:", age)
    print("Nhiệt độ:", body_temperature, "°C")
    print("Số ngày bệnh:", days_sick)

    print("\nTình trạng:", health_status)
    print("Mức độ ưu tiên:", priority)

    print("\nTổng chi phí:", total_costs, "VND")
    print("Mức độ chi phí: ",fee_level)

    
