print("     CHÀO MỪNG ĐẾN KIOSK TỰ PHỤC VỤ - SỨC KHỎE VÀNG     ")

patient_name = input("1. Vui lòng nhập HỌ VÀ TÊN của bạn (VD: Nguyen Van A): ")
patient_age = int(input("2. Nhập TUỔI của bạn - Chỉ gõ số nguyên (VD: 35): "))
spo2_level = float(input("3. Nhập nồng độ oxy SpO2 (%) - Chỉ gõ số (VD: 98): "))
heart_rate = int(input("4. Nhập NHỊP TIM (nhịp/phút) - Chỉ gõ số nguyên (VD: 85): "))
has_insurance = input("5. Bạn có thẻ Bảo hiểm Y tế không? (Chỉ gõ 'yes' hoặc 'no'): ")

if spo2_level < 90 or heart_rate > 120:
    triage_status = "ĐỎ (CẤP CỨU KHẨN - Chuyển ngay vào phòng cấp cứu!)"
elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    triage_status = "VÀNG (THEO DÕI SÁT - Cần bác sĩ đánh giá sớm)"
else:
    triage_status = "XANH (KHÁM THƯỜNG - Sinh hiệu ổn định, chờ tới lượt)"


if patient_age < 6 or patient_age >= 80:
    hospital_fee = 0
elif has_insurance.strip().lower() == "yes":
    hospital_fee = 250000
else:
    hospital_fee = 500000

print("               PHIẾU KHÁM BỆNH ĐIỆN TỬ               ")
print(f"Họ và tên bệnh nhân: {patient_name.title()}")
print(f"Tuổi: {patient_age}")
print(f"Chỉ số SpO2: {spo2_level} %")
print(f"Nhịp tim: {heart_rate} bpm")
print(">> KẾT QUẢ PHÂN LUỒNG <<")
print(triage_status)
print(f"Tạm ứng viện phí    : {hospital_fee:,} VNĐ")
print("      Vui lòng mang phiếu này đến quầy thu ngân.      \n")