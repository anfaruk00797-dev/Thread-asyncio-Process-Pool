# Python Concurrency Examples (Thread, Asyncio, Process Pool)

คำอธิบายโครงงาน

# โครงงานนี้จัดทำขึ้นเพื่อทดลองและทำความเข้าใจการทำงานของ Concurrency ในภาษา Python โดยใช้เทคนิค 3 แบบ ได้แก่

Thread

Asyncio

Process Pool

แต่ละโปรแกรมเป็นตัวอย่างขนาดเล็ก เพื่อแสดงให้เห็นว่าแต่ละเทคนิคเหมาะกับงานประเภทใด

รายละเอียดแต่ละโปรแกรม
1) thread_download.py (Thread)

จำลองการดาวน์โหลดไฟล์หลายไฟล์พร้อมกัน
ใช้ threading.Thread

ลักษณะงาน:

เป็นงานประเภท I/O-bound (มีการรอเวลา)

ใช้ time.sleep() จำลองการดาวน์โหลด

จุดประสงค์:
แสดงให้เห็นว่า Thread เหมาะกับงานที่มีการรอ เช่น อ่านไฟล์ หรือรอเครือข่าย

รันด้วยคำสั่ง:

python thread_download.py
2) asyncio_order.py (Asyncio)

จำลองการเตรียมอาหารหลายโต๊ะพร้อมกัน
ใช้ async / await และ asyncio.gather()

ลักษณะงาน:

เป็นงานแบบ asynchronous

ใช้ asyncio.sleep() จำลองเวลาเตรียมอาหาร

จุดประสงค์:
แสดงให้เห็นการทำงานของ event loop และการจัดการงานหลายงานพร้อมกันด้วย asyncio

รันด้วยคำสั่ง:

python asyncio_order.py
3) process_prime.py (Process Pool)

คำนวณจำนวนเฉพาะในช่วงตัวเลขขนาดใหญ่
ใช้ concurrent.futures.ProcessPoolExecutor

ลักษณะงาน:

เป็นงานประเภท CPU-bound (คำนวณหนัก)

แบ่งช่วงตัวเลขให้หลาย process ทำงานพร้อมกัน

จุดประสงค์:
แสดงให้เห็นว่า Process Pool เหมาะกับงานที่ใช้ CPU มาก และสามารถใช้หลาย core ได้

รันด้วยคำสั่ง:

python process_prime.py
สรุปความแตกต่าง
เทคนิค	เหมาะกับงานประเภท
Thread	I/O-bound
Asyncio	Asynchronous I/O
Process Pool	CPU-bound

# สิ่งที่ได้เรียนรู้

เข้าใจความแตกต่างของ Thread, Asyncio และ Process Pool

เห็นผลของการทำงานแบบ Concurrency ต่อเวลาในการประมวลผล

เข้าใจว่าแต่ละเทคนิคเหมาะกับงานคนละประเภท