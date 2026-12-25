
from datetime import datetime
import time

# บันทึกวันที่และเวลาเริ่มต้น
start_time = datetime.now()
start_clock = time.perf_counter()

print("=" * 40)
print("       โปรแกรมคำนวณดัชนีมวลกาย (BMI)")
print("=" * 40)

print("วันที่ทำงาน:", start_time.strftime("%d/%m/%Y"))
print("เวลาเริ่ม Run:", start_time.strftime("%H:%M:%S"))

print("\nคำอธิบาย:")
print("- น้ำหนัก ให้กรอกเป็นกิโลกรัม (kg)")
print("- ส่วนสูง ให้กรอกเป็นเมตร (m)")
print("- ตัวอย่าง น้ำหนัก 65 kg ส่วนสูง 1.70 m")

print("\n----- กรุณาป้อนข้อมูล -----")

# รับข้อมูลน้ำหนัก
weight = float(input("กรุณาป้อนน้ำหนักของคุณ (กิโลกรัม): "))

# รับข้อมูลส่วนสูง
height = float(input("กรุณาป้อนส่วนสูงของคุณ (เมตร): "))

# ตรวจสอบข้อมูล
if weight <= 0 or height <= 0:
    print("\nข้อผิดพลาด: น้ำหนักและส่วนสูงต้องมากกว่า 0")
else:
    # คำนวณ BMI
    bmi = weight / (height ** 2)

    print("\n----- ผลการคำนวณ -----")
    print(f"น้ำหนัก: {weight:.2f} kg")
    print(f"ส่วนสูง: {height:.2f} m")
    print(f"BMI = {bmi:.2f}")

    # แปลผล BMI
    if bmi < 18.5:
        print("ผลการแปล: น้ำหนักน้อยกว่าเกณฑ์")
    elif bmi < 25:
        print("ผลการแปล: น้ำหนักอยู่ในเกณฑ์ปกติ")
    elif bmi < 30:
        print("ผลการแปล: น้ำหนักเกินเกณฑ์")
    else:
        print("ผลการแปล: อยู่ในเกณฑ์อ้วน")

# บันทึกเวลาสิ้นสุด
end_time = datetime.now()
elapsed = time.perf_counter() - start_clock

# แสดงสรุปการทำงาน
print("\n===== Run Summary =====")
print("วันที่ทำงาน:", start_time.strftime("%d/%m/%Y"))
print("เวลาเริ่ม:", start_time.strftime("%H:%M:%S"))
print("เวลาสิ้นสุด:", end_time.strftime("%H:%M:%S"))
print(f"ใช้เวลาทั้งหมด: {elapsed:.2f} วินาที")
print("สถานะ: Run Completed")
print("=" * 40)
