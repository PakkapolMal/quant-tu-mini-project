# Quant TU — Trading Simulator Mini Project

ทีม Research มีโปรแกรมจำลองซื้อขายที่มีบั๊ก 3 จุด ให้แก้บั๊ก เพิ่ม `--fee` และตรวจงานด้วย tests ตามโจทย์ใน Google Docs

**ใช้ Python 3.10 ขึ้นไป ไม่ต้องติดตั้งแพ็กเกจเพิ่มเติม** ใช้ AI และเอกสารประกอบได้ โดยต้องตรวจผลลัพธ์และอธิบายโค้ดที่ส่งได้

## เริ่มใช้งาน / Quick start

แตก ZIP แล้วเปิด terminal ในโฟลเดอร์ที่มีไฟล์นี้:

```bash
python simulator.py --input events.csv
python simulator.py --input events.csv --fee 5
python -m unittest discover -v
```

หากเครื่องใช้คำสั่ง `python3` ให้ใช้แทน `python` ทั้งสองคำสั่ง

โค้ดตั้งต้นรันได้แต่ผลบางกรณียังไม่ถูกต้อง Test ตัวอย่างมีเพียง 1 ข้อ และการผ่านข้อนี้ไม่ได้หมายความว่าโปรแกรมถูกต้องครบแล้ว

## สิ่งที่ต้องทำ / Tasks

1. แก้บั๊กทั้ง 3 จุดให้ตรงตามกติกา
2. เพิ่ม tests อย่างน้อย 3 ข้อให้ครอบคลุมบั๊กทั้งสาม ควรไม่ผ่านก่อนแก้และผ่านหลังแก้
3. บันทึกแต่ละปัญหาใน `BUG_LOG.md` รวม 3 รายการ
4. เพิ่มการกำหนดค่าธรรมเนียมตอนรัน:

```bash
python simulator.py --input events.csv --fee 5
```

`--fee` เป็นฟีเจอร์ที่ต้องเพิ่มเอง จึงยังใช้ไม่ได้ใน starter ค่านี้ต้องเป็นจำนวนเต็มตั้งแต่ 0 ขึ้นไป ถ้าไม่ระบุให้ใช้ 1 บาท หากค่าไม่ถูกต้องต้องแจ้งข้อผิดพลาดและหยุดก่อนอ่านไฟล์

5. เพิ่ม test สำหรับฟีเจอร์ค่าธรรมเนียมอย่างน้อย 1 ข้อ ใช้ค่าต่างจากค่าเดิม และตรวจผลที่ควรเปลี่ยนตามค่านั้น
6. อัปเดตวิธีรัน บันทึกการใช้ AI และข้อจำกัดใน README นี้

รวม tests ที่ต้องเพิ่มอย่างน้อย 4 ข้อ ไม่นับ test ตัวอย่าง ไม่ต้องทำ GUI, API หรือรายงานสรุปเพิ่มเติม

## กติกา / Rules

- เริ่มด้วยเงิน 10,000 บาทและไม่มีหุ้นทุกครั้งที่เรียก `run_file` หรือรันโปรแกรมใหม่
- อ่านตามลำดับแถว ไม่เรียงตาม event_id และไม่ใช้ราคาจากอนาคต
- `PRICE` อัปเดตราคาล่าสุด `BUY` ซื้อหุ้น และ `SELL` ขายหุ้น
- ราคาและจำนวนหุ้นต้องเป็นจำนวนเต็มบวก ราคาใช้หน่วยบาท
- `PRICE` ที่ไม่ถูกต้องต้องไม่ทับราคาที่ถูกต้องเดิม
- ต้องมีราคาที่ถูกต้องก่อนซื้อขายหุ้นตัวนั้น
- ซื้อ: เงินสดลดลงเท่ากับราคาคูณจำนวนหุ้น บวกค่าธรรมเนียม
- ขาย: เงินสดเพิ่มขึ้นเท่ากับราคาคูณจำนวนหุ้น ลบค่าธรรมเนียม
- ต้องมีเงินพอซื้อรวมค่าธรรมเนียม และมีหุ้นพอขาย เงินสดหลังขายต้องไม่ติดลบด้วย
- คิดค่าธรรมเนียมเฉพาะรายการซื้อขายที่สำเร็จ
- ปฏิเสธทั้งรายการที่ไม่ผ่านกติกา โดยไม่เปลี่ยนเงินสด หุ้น หรือราคาล่าสุด แล้วทำแถวถัดไป
- มูลค่าพอร์ต = เงินสด + ผลรวม (จำนวนหุ้นแต่ละตัว × ราคาล่าสุดของตัวนั้น) ไม่หักค่าธรรมเนียมขายที่ยังไม่เกิดขึ้น
- input มี event_id ไม่ซ้ำ ประเภทเหตุการณ์ถูกต้อง และช่องที่เกี่ยวข้องครบ ช่องอื่นเว้นว่าง ค่าราคา/จำนวนหุ้นอาจเป็นข้อมูลที่ไม่ผ่านกติกา

The simulator starts fresh with THB 10,000. Process rows in file order using only previously received valid prices. Prices and quantities must be positive integers. Reject invalid events without changing state or charging fees. Purchases require cash for both shares and fees; sales require sufficient holdings and non-negative resulting cash. Value the portfolio using the latest valid prices. The starter has three bugs; configurable fees are a separate feature to implement.

## Input / Output

`events.csv` ตรงกับตัวอย่าง 4 เหตุการณ์ในโจทย์ ไม่จำเป็นต้องแก้ไฟล์นี้เพื่อแก้บั๊ก ให้สร้างข้อมูลใหม่ใน tests ได้

โปรแกรมแสดง **JSON หนึ่งบรรทัดต่อเหตุการณ์** ให้แล้ว ไม่ต้องเขียนส่วนแสดงผลใหม่:

| Field | ความหมาย |
|---|---|
| event_id, type, symbol | เหตุการณ์ที่เพิ่งประมวลผล |
| status | accepted หรือ rejected |
| reason | สาเหตุหรือคำอธิบาย |
| cash | เงินสดหลังเหตุการณ์ |
| holdings | dictionary ของหุ้นที่ถือและจำนวนหุ้น (ไม่แสดงตัวที่เหลือ 0) |
| portfolio_value | มูลค่าพอร์ตหลังเหตุการณ์ |

ข้อความใน `reason` ไม่ต้องตรงคำเฉลยทุกตัวอักษร แต่ต้องบอกเหตุผลถูกต้อง ให้คง fields เหล่านี้และคำสั่ง `--input` ไว้ เพิ่ม `--fee` ได้ตามโจทย์ โครงสร้างภายในปรับได้

ผลที่ถูกต้องของตัวอย่างหลังแก้บั๊ก โดยใช้ค่าธรรมเนียม 1 บาท:

| event_id | cash | AAA shares | portfolio_value |
|---|---:|---:|---:|
| 1 | 10000 | 0 | 10000 |
| 2 | 8999 | 10 | 9999 |
| 3 | 8999 | 10 | 10099 |
| 4 | 9438 | 6 | 10098 |

## เขียน tests / Test interface

`Simulator()` เริ่มสถานะใหม่ `process_event(event)` รับ dictionary รูปแบบเดียวกับแถว CSV และคืนผลเหตุการณ์ `snapshot()` คืนสำเนาสถานะ ส่วน `run_file(path)` คืนผลทุกเหตุการณ์ตามลำดับโดยเริ่มรอบใหม่

เพิ่ม tests ใน `test_simulator.py` หรือไฟล์ `test_*.py` ใหม่ได้ ใช้ `unittest` ที่มากับ Python ตัวอย่างที่ให้ตรวจเฉพาะสถานะเริ่มต้น

## ส่งงาน / Submission

ส่ง source code, tests, `BUG_LOG.md` ทั้ง 3 รายการ และ README ที่อัปเดตแล้ว เป็น zip ไฟล์เดียว

### การใช้ AI / AI use

Used **Gemini Neon 4** (Low–Medium effort) under strict workspace rules (`AGENTS.md`: no writing `.py` code and no exact solutions) for:
- Summarizing project requirements, reviewing code changes, and providing debugging hints.
- Learning Python `unittest` syntax and structure.
- Refining English wording in `BUG_LOG.md` and `README.md`, and running git commits.

**Verification / adjustment example:** After implementing `--fee`, I tested `--fee 0` and noticed it fell back to the default fee (`1`). Using the AI's explanation of Python truthiness (`if args.fee:` treating `0` as falsy) and its review of the `SELL` cash check (`self.cash + value - self.fee < 0`), I updated `simulator.py` myself and verified both behaviors with `test_custom_fee` and `python -m unittest discover -v`.

### ข้อจำกัด / Known limitations

The pipeline only stores the latest valid price per symbol and does not record historical prices in the past.

## คะแนน / Scoring

| ด้าน | คะแนน |
|---|---:|
| ความถูกต้องของระบบ | 20 |
| Tests สำหรับบั๊กทั้ง 3 จุด | 15 |
| สาเหตุและวิธีแก้ใน bug log | 10 |
| ฟีเจอร์ค่าธรรมเนียม | 15 |
| Test สำหรับฟีเจอร์ใหม่ | 5 |
| วิธีรันและการส่งมอบ | 5 |
| การนำเสนอและตอบคำถาม | 30 |
| รวม | 100 |
