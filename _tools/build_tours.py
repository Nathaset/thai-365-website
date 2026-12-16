# Generates tour-<id>.html detail pages. Edit TOURS below, then run: python3 _tools/build_tours.py
import json, os, html
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
def b(en, th): return f'<span lang="en">{en}</span><span lang="th">{th}</span>'
def size(src):
    w, h = Image.open(R + src).size; return w, h

COMMON_BRING = [("Swimwear and a towel", "ชุดว่ายน้ำและผ้าเช็ดตัว"), ("Reef-safe sunscreen, hat and sunglasses", "ครีมกันแดดที่ไม่ทำลายปะการัง หมวก และแว่นกันแดด"),
  ("A change of clothes", "เสื้อผ้าสำหรับเปลี่ยน"), ("Waterproof bag for your phone", "ถุงกันน้ำใส่โทรศัพท์"), ("Some cash for extras", "เงินสดสำหรับค่าใช้จ่ายส่วนตัว")]
SEA_NOTES = [("Times are approximate and can change with weather, tides and sea conditions.", "เวลาเป็นเวลาโดยประมาณ อาจเปลี่ยนตามสภาพอากาศ น้ำขึ้นน้ำลง และคลื่นลม"),
  ("Speedboat rides can be bumpy. Not recommended during pregnancy or for people with back problems.", "เรือสปีดโบ๊ทอาจกระแทกคลื่น ไม่แนะนำสำหรับผู้ตั้งครรภ์หรือผู้มีปัญหาหลัง"),
  ("If the authorities close the sea for safety, we will contact you about a new date or other options.", "หากทางการประกาศงดเดินเรือเพื่อความปลอดภัย เราจะติดต่อเพื่อเลื่อนวันหรือเสนอทางเลือกอื่น")]
BOAT_INC = [("Hotel pick-up and drop-off (main Phuket areas)", "รถรับ-ส่งโรงแรม (พื้นที่หลักในภูเก็ต)"), ("Speedboat trip with English/Thai-speaking guide", "เรือสปีดโบ๊ทพร้อมไกด์ภาษาอังกฤษ/ไทย"),
  ("Lunch, drinking water, soft drinks and fresh fruit", "อาหารกลางวัน น้ำดื่ม น้ำอัดลม และผลไม้"), ("Snorkel mask and life jacket", "หน้ากากดำน้ำและเสื้อชูชีพ")]
BOAT_EXC = [("National park entry fee, unless stated in your quote", "ค่าธรรมเนียมอุทยานแห่งชาติ (หากไม่ได้ระบุในใบเสนอราคา)"), ("Pick-up from outside the main areas (small extra charge)", "รับนอกพื้นที่หลัก (มีค่าใช้จ่ายเพิ่มเล็กน้อย)"),
  ("Fins, photos and personal expenses", "ตีนกบ ค่ารูปถ่าย และค่าใช้จ่ายส่วนตัว")]
FAQ = [(("What time is pick-up?", "รถมารับกี่โมง?"), ("Pick-up time depends on your hotel. We confirm the exact time the day before.", "เวลารับขึ้นอยู่กับที่ตั้งโรงแรม เราจะแจ้งเวลาที่แน่นอนล่วงหน้า 1 วัน")),
  (("Can I book a private boat?", "เหมาเรือส่วนตัวได้ไหม?"), ("Yes. Private speedboats and long-tail boats can be arranged for families and groups. Ask us for a quote.", "ได้ครับ จัดเรือสปีดโบ๊ทหรือเรือหางยาวส่วนตัวสำหรับครอบครัวและกรุ๊ปได้ สอบถามราคาได้เลย")),
  (("Do I pay now?", "ต้องจ่ายเงินตอนจองไหม?"), ("No. Send a request first. We reply with the price and pick-up time, then confirm your booking.", "ยังไม่ต้องครับ ส่งคำขอจองก่อน เราจะตอบกลับพร้อมราคาและเวลารับ แล้วจึงยืนยันการจอง"))]

TOURS = [
 dict(id="phiphi", area="phuket", name=("Phi Phi Islands & Maya Bay by speedboat","เกาะพีพี อ่าวมาหยา โดยเรือสปีดโบ๊ท"),
  imgs=[("assets/img/phiphi.webp","Phi Phi Islands"),("assets/img/pileh.webp","Pileh Lagoon"),("assets/img/g/kb4.webp","Phi Phi Don viewpoint"),("assets/img/khai.webp","Khai Island")],
  facts=[(("Duration","ระยะเวลา"),("Full day, about 9 hours","เต็มวัน ประมาณ 9 ชั่วโมง")),(("Pick-up","เวลารับ"),("07:00 – 08:00","07:00 – 08:00 น.")),(("Boat","เรือ"),("Speedboat, join tour","เรือสปีดโบ๊ท แบบจอยทัวร์")),(("Guide","ไกด์"),("English / Thai","อังกฤษ / ไทย"))],
  overview=[("The classic Andaman island day: limestone cliffs, turquoise lagoons and white sand. We visit Maya Bay, made famous by the film The Beach, swim and snorkel around Phi Phi Leh, and stop for lunch on Phi Phi Don.","ทริปทะเลอันดามันยอดนิยม หน้าผาหินปูน ลากูนสีเขียวมรกต และหาดทรายขาว แวะอ่าวมาหยาที่โด่งดังจากภาพยนตร์ The Beach เล่นน้ำดำน้ำรอบเกาะพีพีเล และทานอาหารกลางวันที่เกาะพีพีดอน"),
   ("On the way back we stop at Khai Island for a last swim on soft white sand before returning to Phuket.","ขากลับแวะเกาะไข่ เล่นน้ำบนหาดทรายขาวนุ่มอีกครั้งก่อนกลับภูเก็ต")],
  hi=[("Maya Bay, walking in from the back of the island","อ่าวมาหยา เดินเข้าทางด้านหลังเกาะ"),("Pileh Lagoon's green water inside the cliffs","น้ำสีเขียวมรกตในอ่าวปิเละ"),("Viking Cave from the boat","ชมถ้ำไวกิ้งจากเรือ"),("Snorkelling with tropical fish","ดำน้ำตื้นดูปลาสวยงาม"),("Lunch on Phi Phi Don","อาหารกลางวันที่เกาะพีพีดอน"),("Swim at Khai Island","เล่นน้ำที่เกาะไข่")],
  plan=[("07:00","Hotel pick-up and transfer to the pier","รถรับจากโรงแรมไปท่าเรือ"),("08:30","Check-in, coffee and safety briefing","ลงทะเบียน กาแฟ และฟังคำแนะนำความปลอดภัย"),("09:00","Depart by speedboat","ออกเดินทางด้วยเรือสปีดโบ๊ท"),("10:00","Maya Bay on Phi Phi Leh","อ่าวมาหยา เกาะพีพีเล"),("11:00","Pileh Lagoon, Viking Cave and snorkelling","อ่าวปิเละ ถ้ำไวกิ้ง และดำน้ำตื้น"),("12:30","Lunch on Phi Phi Don","อาหารกลางวันที่เกาะพีพีดอน"),("14:30","Swim and relax at Khai Island","เล่นน้ำพักผ่อนที่เกาะไข่"),("16:00","Back at the pier, transfer to your hotel","ถึงท่าเรือ รถส่งกลับโรงแรม")],
  inc=BOAT_INC, exc=BOAT_EXC, bring=COMMON_BRING, notes=SEA_NOTES),
 dict(id="jamesbond", area="phangnga", name=("James Bond Island by speedboat","เกาะเจมส์บอนด์ โดยเรือสปีดโบ๊ท"),
  imgs=[("assets/img/jamesbond.webp","James Bond Island"),("assets/img/g/pn3.webp","Koh Panyee village"),("assets/img/g/pn2.webp","Floating football pitch"),("assets/img/g/pn6.webp","Long-tail boat in Phang Nga Bay")],
  facts=[(("Duration","ระยะเวลา"),("Full day, about 9 hours","เต็มวัน ประมาณ 9 ชั่วโมง")),(("Pick-up","เวลารับ"),("07:30 – 08:30","07:30 – 08:30 น.")),(("Boat","เรือ"),("Speedboat, join tour","เรือสปีดโบ๊ท แบบจอยทัวร์")),(("Guide","ไกด์"),("English / Thai","อังกฤษ / ไทย"))],
  overview=[("A day among the limestone towers of Phang Nga Bay. Paddle by canoe into hidden lagoons, stand under the famous needle rock of Koh Tapu, and have lunch at Koh Panyee, a fishing village built on stilts.","หนึ่งวันท่ามกลางเขาหินปูนในอ่าวพังงา นั่งแคนูเข้าลากูนที่ซ่อนอยู่กลางเกาะ ชมเกาะตะปูอันโด่งดัง และทานอาหารกลางวันที่เกาะปันหยี หมู่บ้านชาวประมงบนเสาเหนือน้ำ"),
   ("The bay is sheltered, so the water is usually calm, which makes this trip good for families.","อ่าวพังงาเป็นอ่าวปิด น้ำมักสงบ จึงเหมาะกับครอบครัว")],
  hi=[("Khao Phing Kan and Koh Tapu (James Bond Island)","เขาพิงกันและเกาะตะปู (เกาะเจมส์บอนด์)"),("Sea canoe through caves at Hong and Panak islands","พายแคนูลอดถ้ำที่เกาะห้องและเกาะปันหยัก"),("Koh Panyee stilt village and floating football pitch","หมู่บ้านเกาะปันหยีและสนามฟุตบอลลอยน้ำ"),("Seafood lunch","อาหารกลางวันซีฟู้ด"),("Beach stop for a swim","แวะเล่นน้ำที่ชายหาด")],
  plan=[("07:30","Hotel pick-up and transfer to the pier","รถรับจากโรงแรมไปท่าเรือ"),("09:00","Depart by speedboat into Phang Nga Bay","ออกเดินทางด้วยเรือสปีดโบ๊ทเข้าอ่าวพังงา"),("10:00","Sea canoe at Hong and Panak islands","พายแคนูที่เกาะห้องและเกาะปันหยัก"),("11:30","James Bond Island","เกาะเจมส์บอนด์"),("12:30","Lunch at Koh Panyee","อาหารกลางวันที่เกาะปันหยี"),("14:00","Beach stop and swim","แวะชายหาด เล่นน้ำ"),("16:00","Back at the pier, transfer to your hotel","ถึงท่าเรือ รถส่งกลับโรงแรม")],
  inc=BOAT_INC+[("Sea canoe with paddler","เรือแคนูพร้อมฝีพาย")], exc=BOAT_EXC, bring=COMMON_BRING, notes=SEA_NOTES[:1]+SEA_NOTES[2:]+[("Koh Panyee is a Muslim village. Please dress modestly when walking around.","เกาะปันหยีเป็นชุมชนมุสลิม กรุณาแต่งกายสุภาพเมื่อเดินในหมู่บ้าน")]),
 dict(id="similan", area="phangnga", name=("Similan Islands by speedboat","หมู่เกาะสิมิลัน โดยเรือสปีดโบ๊ท"),
  imgs=[("assets/img/similan.webp","Similan Islands")],
  facts=[(("Duration","ระยะเวลา"),("Full day, about 12 hours","เต็มวัน ประมาณ 12 ชั่วโมง")),(("Season","ฤดูกาล"),("15 Oct – 15 May only","15 ต.ค. – 15 พ.ค. เท่านั้น")),(("Pick-up","เวลารับ"),("06:00 – 06:30 (Phuket)","06:00 – 06:30 น. (ภูเก็ต)")),(("Boat","เรือ"),("Speedboat from Thap Lamu","เรือสปีดโบ๊ทจากท่าทับละมุ"))],
  overview=[("The Similan Islands are a national park of granite islands about an hour and a half by speedboat from Thap Lamu pier, north of Khao Lak. The water is famously clear, with coral, turtles and schools of fish close to the surface.","หมู่เกาะสิมิลันเป็นอุทยานแห่งชาติ เกาะหินแกรนิตห่างจากท่าเรือทับละมุ (เหนือเขาหลัก) ราวชั่วโมงครึ่งโดยเรือสปีดโบ๊ท น้ำใสมาก มีปะการัง เต่าทะเล และฝูงปลาใกล้ผิวน้ำ"),
   ("The park opens only from 15 October to 15 May, and visitor numbers are limited, so book early in high season.","อุทยานเปิดเฉพาะ 15 ตุลาคม – 15 พฤษภาคม และจำกัดจำนวนนักท่องเที่ยว ช่วงไฮซีซั่นควรจองล่วงหน้า")],
  hi=[("Sail Rock viewpoint on Island 8","จุดชมวิวหินเรือใบ เกาะแปด"),("Donald Duck Bay","อ่าวโดนัลด์ดั๊ก"),("Snorkelling at two or three reef sites","ดำน้ำตื้น 2–3 จุด"),("White-sand beaches at Koh Miang","หาดทรายขาวเกาะเมียง"),("Lunch on the island","อาหารกลางวันบนเกาะ")],
  plan=[("06:00","Hotel pick-up in Phuket (earlier from the south)","รถรับจากโรงแรมในภูเก็ต (ทางใต้รับเร็วกว่า)"),("08:00","Breakfast and check-in at Thap Lamu pier","อาหารเช้าและลงทะเบียนที่ท่าเรือทับละมุ"),("08:30","Depart by speedboat","ออกเดินทางด้วยเรือสปีดโบ๊ท"),("10:00","Snorkelling at the first reef","ดำน้ำตื้นจุดแรก"),("11:00","Island 8: Sail Rock and Donald Duck Bay","เกาะแปด หินเรือใบ และอ่าวโดนัลด์ดั๊ก"),("12:30","Lunch on Koh Miang","อาหารกลางวันที่เกาะเมียง"),("13:30","Snorkelling and beach time","ดำน้ำตื้นและพักผ่อนบนหาด"),("15:00","Return to Thap Lamu","เดินทางกลับท่าทับละมุ"),("18:00","Drop-off at your Phuket hotel","ถึงโรงแรมในภูเก็ต")],
  inc=[("Hotel pick-up and drop-off (main Phuket and Khao Lak areas)","รถรับ-ส่งโรงแรม (พื้นที่หลักในภูเก็ตและเขาหลัก)")]+BOAT_INC[1:]+[("Breakfast at the pier","อาหารเช้าที่ท่าเรือ")], exc=BOAT_EXC, bring=COMMON_BRING+[("Passport or ID (park tickets are named)","หนังสือเดินทางหรือบัตรประชาชน (ตั๋วอุทยานระบุชื่อ)")], notes=SEA_NOTES),
 dict(id="krabi4", area="krabi", name=("Krabi 4 Islands by speedboat","ทะเลกระบี่ 4 เกาะ โดยเรือสปีดโบ๊ท"),
  imgs=[("assets/img/krabi4.webp","Krabi 4 Islands"),("assets/img/g/kb5.webp","Poda Island"),("assets/img/g/kb2.webp","Phra Nang beach"),("assets/img/railay.webp","Railay")],
  facts=[(("Duration","ระยะเวลา"),("Full day, about 7 hours","เต็มวัน ประมาณ 7 ชั่วโมง")),(("Departs","ออกเดินทาง"),("Ao Nang, Krabi","อ่าวนาง กระบี่")),(("Boat","เรือ"),("Speedboat, join tour","เรือสปีดโบ๊ท แบบจอยทัวร์")),(("From Phuket","จากภูเก็ต"),("Ask us about transfer","สอบถามรถรับส่งเพิ่มเติม"))],
  overview=[("Four islands close to Ao Nang in one easy day. Swim at Poda, walk the sandbar at Tup Island at low tide, snorkel near Chicken Island and finish at Phra Nang Cave beach under the Railay cliffs.","เที่ยว 4 เกาะใกล้อ่าวนางในวันเดียว เล่นน้ำเกาะปอดะ เดินทะเลแหวกเกาะทับตอนน้ำลง ดำน้ำตื้นใกล้เกาะไก่ และปิดท้ายที่หาดถ้ำพระนางใต้หน้าผาไร่เลย์"),
   ("Boat rides are short, so it's a relaxed trip for families and first-time island hoppers.","นั่งเรือระยะสั้น เป็นทริปสบายๆ เหมาะกับครอบครัวและคนที่เที่ยวเกาะครั้งแรก")],
  hi=[("Poda Island's white beach","หาดทรายขาวเกาะปอดะ"),("Tup Island sandbar","ทะเลแหวกเกาะทับ"),("Chicken Island rock","เกาะไก่"),("Phra Nang Cave beach","หาดถ้ำพระนาง"),("Snorkelling","ดำน้ำตื้น")],
  plan=[("08:00","Hotel pick-up in Ao Nang / Krabi","รถรับจากโรงแรมในอ่าวนาง / กระบี่"),("09:00","Depart by speedboat","ออกเดินทางด้วยเรือสปีดโบ๊ท"),("09:30","Phra Nang Cave beach","หาดถ้ำพระนาง"),("10:45","Chicken Island and snorkelling","เกาะไก่ และดำน้ำตื้น"),("11:45","Tup Island sandbar","ทะเลแหวกเกาะทับ"),("12:30","Lunch and swim at Poda Island","อาหารกลางวันและเล่นน้ำที่เกาะปอดะ"),("15:00","Back to Ao Nang, transfer to your hotel","กลับอ่าวนาง รถส่งกลับโรงแรม")],
  inc=[("Hotel pick-up and drop-off in Ao Nang / Krabi","รถรับ-ส่งโรงแรมในอ่าวนาง / กระบี่")]+BOAT_INC[1:], exc=BOAT_EXC, bring=COMMON_BRING, notes=SEA_NOTES),
 dict(id="hong", area="krabi", name=("Hong Islands by speedboat","หมู่เกาะห้อง โดยเรือสปีดโบ๊ท"),
  imgs=[("assets/img/hong.webp","Hong Islands"),("assets/img/g/kb6.webp","Limestone islands off Krabi")],
  facts=[(("Duration","ระยะเวลา"),("Full day, about 7 hours","เต็มวัน ประมาณ 7 ชั่วโมง")),(("Departs","ออกเดินทาง"),("Ao Nang, Krabi","อ่าวนาง กระบี่")),(("Boat","เรือ"),("Speedboat, join tour","เรือสปีดโบ๊ท แบบจอยทัวร์")),(("From Phuket","จากภูเก็ต"),("Ask us about transfer","สอบถามรถรับส่งเพิ่มเติม"))],
  overview=[("The Hong Islands hide a lagoon inside a ring of tall cliffs, reached by boat at high tide. Around it are quiet beaches, a viewpoint over the island group and clear water for snorkelling.","หมู่เกาะห้องมีลากูนซ่อนอยู่ในวงล้อมของหน้าผาสูง เข้าได้ทางเรือช่วงน้ำขึ้น รอบๆ มีหาดเงียบสงบ จุดชมวิวหมู่เกาะ และน้ำใสสำหรับดำน้ำตื้น"),
   ("It's a quieter alternative to Phi Phi, with less time on the boat.","เป็นทางเลือกที่เงียบกว่าพีพี และนั่งเรือน้อยกว่า")],
  hi=[("Hong Lagoon","ลากูนเกาะห้อง"),("Hong Island viewpoint","จุดชมวิวเกาะห้อง"),("Lading Island beach","หาดเกาะลาดิง"),("Pakbia Island","เกาะผักเบี้ย"),("Snorkelling","ดำน้ำตื้น")],
  plan=[("08:00","Hotel pick-up in Ao Nang / Krabi","รถรับจากโรงแรมในอ่าวนาง / กระบี่"),("09:00","Depart by speedboat","ออกเดินทางด้วยเรือสปีดโบ๊ท"),("09:45","Hong Lagoon and viewpoint","ลากูนเกาะห้องและจุดชมวิว"),("11:00","Swim and lunch on Hong Island beach","เล่นน้ำและอาหารกลางวันที่หาดเกาะห้อง"),("13:00","Pakbia Island and snorkelling","เกาะผักเบี้ยและดำน้ำตื้น"),("14:00","Lading Island beach","หาดเกาะลาดิง"),("15:30","Back to Ao Nang, transfer to your hotel","กลับอ่าวนาง รถส่งกลับโรงแรม")],
  inc=[("Hotel pick-up and drop-off in Ao Nang / Krabi","รถรับ-ส่งโรงแรมในอ่าวนาง / กระบี่")]+BOAT_INC[1:], exc=BOAT_EXC, bring=COMMON_BRING, notes=SEA_NOTES),
 dict(id="phangngabay", area="phangnga", name=("Phang Nga Bay by big boat & sea canoe","อ่าวพังงา เรือใหญ่และพายแคนู"),
  imgs=[("assets/img/phangnga.webp","Phang Nga Bay"),("assets/img/phangnga-bay.webp","Limestone islands"),("assets/img/g/pn5.webp","Mangroves"),("assets/img/g/pn1.webp","Koh Tapu"),("assets/img/g/pn4.webp","Samet Nangshe view")],
  facts=[(("Duration","ระยะเวลา"),("Full day, about 9 hours","เต็มวัน ประมาณ 9 ชั่วโมง")),(("Pick-up","เวลารับ"),("07:30 – 08:30","07:30 – 08:30 น.")),(("Boat","เรือ"),("Big boat + sea canoe","เรือใหญ่ + เรือแคนู")),(("Good for","เหมาะกับ"),("Families, older guests","ครอบครัว ผู้สูงอายุ"))],
  overview=[("A slower, more comfortable way to see Phang Nga Bay. Cruise on a large boat with shade and seating, then switch to a sea canoe while a guide paddles you through caves into the hidden lagoons.","เที่ยวอ่าวพังงาแบบสบายๆ ล่องเรือใหญ่มีหลังคาและที่นั่ง แล้วเปลี่ยนลงเรือแคนูให้ไกด์พายพาลอดถ้ำเข้าไปในลากูนที่ซ่อนอยู่"),
   ("No bumpy speedboat ride, so it suits young children and older travellers.","ไม่ต้องนั่งเรือสปีดโบ๊ทที่กระแทกคลื่น เหมาะกับเด็กเล็กและผู้สูงอายุ")],
  hi=[("Comfortable big-boat cruise","ล่องเรือใหญ่สบายๆ"),("Sea canoe into hongs (lagoons)","พายแคนูเข้าห้องลากูน"),("James Bond Island","เกาะเจมส์บอนด์"),("Lunch on board","อาหารกลางวันบนเรือ"),("Beach stop","แวะชายหาด")],
  plan=[("07:30","Hotel pick-up and transfer to the pier","รถรับจากโรงแรมไปท่าเรือ"),("09:00","Board the big boat and cruise into the bay","ขึ้นเรือใหญ่ ล่องเข้าอ่าวพังงา"),("10:30","Sea canoe through caves and lagoons","พายแคนูลอดถ้ำและลากูน"),("12:00","Lunch on board","อาหารกลางวันบนเรือ"),("13:00","James Bond Island","เกาะเจมส์บอนด์"),("14:30","Beach stop and swim","แวะชายหาด เล่นน้ำ"),("16:30","Back at the pier, transfer to your hotel","ถึงท่าเรือ รถส่งกลับโรงแรม")],
  inc=[BOAT_INC[0],("Big boat cruise with English/Thai-speaking guide","ล่องเรือใหญ่พร้อมไกด์ภาษาอังกฤษ/ไทย"),("Sea canoe with paddler","เรือแคนูพร้อมฝีพาย"),BOAT_INC[2],("Life jacket","เสื้อชูชีพ")], exc=BOAT_EXC, bring=COMMON_BRING, notes=[SEA_NOTES[0],SEA_NOTES[2]]),
 dict(id="khai", area="phuket", name=("Khai Islands by speedboat","เกาะไข่ โดยเรือสปีดโบ๊ท"),
  imgs=[("assets/img/khai.webp","Khai Island"),("assets/img/sandbar.webp","White sand and clear water")],
  facts=[(("Duration","ระยะเวลา"),("Half day, about 5 hours","ครึ่งวัน ประมาณ 5 ชั่วโมง")),(("Pick-up","เวลารับ"),("08:00 – 08:30","08:00 – 08:30 น.")),(("Boat","เรือ"),("Speedboat, join tour","เรือสปีดโบ๊ท แบบจอยทัวร์")),(("Good for","เหมาะกับ"),("Families, short stays","ครอบครัว คนมีเวลาน้อย"))],
  overview=[("The Khai Islands are small white-sand islands only a short boat ride from Phuket's east coast. The water is clear and shallow, with lots of fish, so it's an easy first island trip for children.","เกาะไข่เป็นเกาะเล็กหาดทรายขาว นั่งเรือจากฝั่งตะวันออกของภูเก็ตไม่ไกล น้ำใสและตื้น ปลาเยอะ เหมาะเป็นทริปเกาะแรกของเด็กๆ"),
   ("You're back at your hotel by early afternoon, with time to rest or explore.","กลับถึงโรงแรมช่วงบ่าย มีเวลาพักผ่อนหรือเที่ยวต่อ")],
  hi=[("Khai Nok and Khai Nai islands","เกาะไข่นอกและเกาะไข่ใน"),("Snorkelling with fish in shallow water","ดำน้ำดูปลาในน้ำตื้น"),("Short boat ride","นั่งเรือไม่ไกล"),("Beach time","พักผ่อนบนชายหาด")],
  plan=[("08:00","Hotel pick-up and transfer to the pier","รถรับจากโรงแรมไปท่าเรือ"),("09:00","Depart by speedboat","ออกเดินทางด้วยเรือสปีดโบ๊ท"),("09:30","Khai Nai: swim and snorkel","เกาะไข่ใน เล่นน้ำ ดำน้ำตื้น"),("11:00","Khai Nok: beach and snack","เกาะไข่นอก ชายหาด และของว่าง"),("12:30","Back at the pier, transfer to your hotel","ถึงท่าเรือ รถส่งกลับโรงแรม")],
  inc=[BOAT_INC[0],BOAT_INC[1],("Drinking water and fruit (lunch depends on the program)","น้ำดื่มและผลไม้ (อาหารกลางวันขึ้นอยู่กับโปรแกรม)"),BOAT_INC[3]], exc=BOAT_EXC[1:], bring=COMMON_BRING, notes=SEA_NOTES),
 dict(id="city", area="phuket", name=("Phuket city tour","ทัวร์เมืองภูเก็ต"),
  imgs=[("assets/img/citytour.webp","Phuket city tour"),("assets/img/g/pk3.webp","Big Buddha"),("assets/img/g/pk1.webp","Phuket Old Town"),("assets/img/g/pk2.webp","Sino-Portuguese shophouses"),("assets/img/g/pk5.webp","Kata and Karon")],
  facts=[(("Duration","ระยะเวลา"),("Half day, about 5 hours","ครึ่งวัน ประมาณ 5 ชั่วโมง")),(("Pick-up","เวลารับ"),("09:00 or 13:00","09:00 หรือ 13:00 น.")),(("Transport","การเดินทาง"),("Air-conditioned car or van","รถยนต์หรือรถตู้ปรับอากาศ")),(("Good for","เหมาะกับ"),("Rainy days, first-timers","วันฝนตก มาภูเก็ตครั้งแรก"))],
  overview=[("See Phuket's landmarks in half a day: the sea view from Karon Viewpoint, the Big Buddha on Nakkerd Hill, Wat Chalong temple and the colourful streets of Phuket Old Town.","เที่ยวจุดเด่นของภูเก็ตในครึ่งวัน วิวทะเลจากจุดชมวิวกะรน พระใหญ่บนยอดเขานาคเกิด วัดฉลอง และถนนสีสันสดใสในย่านเมืองเก่า"),
   ("It's a good choice for your first day, a rainy day or a break between boat trips.","เหมาะสำหรับวันแรก วันฝนตก หรือวันพักระหว่างทริปทะเล")],
  hi=[("Karon Viewpoint","จุดชมวิวกะรน"),("Big Buddha","พระใหญ่ภูเก็ต"),("Wat Chalong","วัดฉลอง"),("Phuket Old Town","ย่านเมืองเก่าภูเก็ต"),("Photo stops on the way","แวะถ่ายรูประหว่างทาง")],
  plan=[("09:00","Hotel pick-up","รถรับจากโรงแรม"),("09:45","Karon Viewpoint","จุดชมวิวกะรน"),("10:30","Big Buddha","พระใหญ่ภูเก็ต"),("11:30","Wat Chalong","วัดฉลอง"),("12:30","Phuket Old Town walk","เดินเที่ยวย่านเมืองเก่า"),("14:00","Drop-off at your hotel","ส่งกลับโรงแรม")],
  inc=[("Hotel pick-up and drop-off","รถรับ-ส่งโรงแรม"),("Air-conditioned car or van with driver","รถปรับอากาศพร้อมคนขับ"),("Drinking water","น้ำดื่ม")], exc=[("Meals and entrance donations","ค่าอาหารและเงินทำบุญ"),("Guide (available on request)","ไกด์ (จัดให้ได้ตามคำขอ)"),("Personal expenses","ค่าใช้จ่ายส่วนตัว")],
  bring=[("Clothes covering shoulders and knees for temples","เสื้อผ้าคลุมไหล่และเข่าสำหรับเข้าวัด"),("Hat, sunglasses and sunscreen","หมวก แว่นกันแดด และครีมกันแดด"),("Comfortable shoes","รองเท้าที่เดินสบาย"),("Some cash","เงินสดเล็กน้อย")],
  notes=[("You can change the order or add stops such as Promthep Cape. Just tell us.","สลับลำดับหรือเพิ่มจุดแวะ เช่น แหลมพรหมเทพ ได้ แจ้งเราได้เลย")]),
]
AREA = {"phuket":("Phuket","ภูเก็ต"),"phangnga":("Phang Nga","พังงา"),"krabi":("Krabi","กระบี่")}

HEAD = open(R+"tours.html",encoding="utf-8").read().split("<body")[0]
def page(t):
    tid=t["id"]; en,th=t["name"]; area=AREA[t["area"]]
    desc_en=t["overview"][0][0]; desc_th=t["overview"][0][1]
    head=HEAD
    import re
    head=re.sub(r"<title>.*?</title>",f"<title>{html.escape(en)} | {th} | Thai365</title>",head,flags=re.S)
    head=re.sub(r'<meta name="description" content="[^"]*"',f'<meta name="description" content="{html.escape(desc_en[:150])} {th}"',head)
    head=re.sub(r'<link rel="canonical" href="[^"]*"',f'<link rel="canonical" href="https://thai-365.com/tour-{tid}.html"',head)
    head=re.sub(r'<meta property="og:title" content="[^"]*"',f'<meta property="og:title" content="{html.escape(en)} | Thai365"',head)
    head=re.sub(r'<meta property="og:description" content="[^"]*"',f'<meta property="og:description" content="{html.escape(desc_en[:150])}"',head)
    head=re.sub(r'<meta property="og:url" content="[^"]*"',f'<meta property="og:url" content="https://thai-365.com/tour-{tid}.html"',head)
    head=re.sub(r'<meta property="og:image" content="[^"]*"',f'<meta property="og:image" content="https://thai-365.com/{t["imgs"][0][0]}"',head)
    head=re.sub(r'<script type="application/ld\+json">.*?</script>','<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"TouristTrip","name":en,"description":desc_en,"image":"https://thai-365.com/"+t["imgs"][0][0],"touristType":"Leisure","provider":{"@type":"TravelAgency","name":"Thai365","url":"https://thai-365.com/","telephone":"+66817199504"},"itinerary":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"name":p[1]} for i,p in enumerate(t["plan"])]}},ensure_ascii=False)+'</script>',head,flags=re.S)
    m,ma=t["imgs"][0]; w,h=size(m)
    thumbs="".join(f'<figure style="--ar:{size(s)[0]/size(s)[1]:.3f}"><button type="button" class="zoom" aria-label="{html.escape(a)}"><img src="{s}" alt="{html.escape(a)}" loading="lazy" width="{size(s)[0]}" height="{size(s)[1]}"></button></figure>' for s,a in t["imgs"][1:])
    facts="".join(f'<div><dt>{b(*k)}</dt><dd>{b(*v)}</dd></div>' for k,v in t["facts"])
    ov="".join(f'<p>{b(*p)}</p>' for p in t["overview"])
    hi="".join(f'<li>{b(*x)}</li>' for x in t["hi"])
    plan="".join(f'<li><b>{tm}</b><p>{b(e,h_)}</p></li>' for tm,e,h_ in t["plan"])
    ul=lambda L,c: f'<ul class="{c}">'+"".join(f'<li>{b(*x)}</li>' for x in L)+'</ul>'
    faq="".join(f'<details><summary>{b(*q)}</summary><p>{b(*a)}</p></details>' for q,a in FAQ)
    rel=[x for x in TOURS if x["id"]!=tid and x["area"]==t["area"]]+[x for x in TOURS if x["id"]!=tid and x["area"]!=t["area"]]
    relh="".join(f'<a class="rel" href="tour-{x["id"]}.html"><img src="{x["imgs"][0][0]}" alt="" loading="lazy"><span>{b(*x["name"])}</span></a>' for x in rel[:3])
    return f'''{head}<body data-page="tours">
<header id="hd"></header>
<main class="tp">
<div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">{b("Home","หน้าแรก")}</a> › <a href="tours.html">{b("Tours","ทัวร์")}</a> › <a href="tours.html#{t["area"]}">{b(*area)}</a></nav>
  <h1>{b(en,th)}</h1>
  <dl class="tfacts">{facts}</dl>
  <div class="tp-grid">
    <div class="tp-main">
      <figure class="tp-hero"><button type="button" class="zoom" aria-label="{html.escape(ma)}"><img src="{m}" alt="{html.escape(ma)}" width="{w}" height="{h}"></button></figure>
      {f'<div class="gal"><div class="gal-row">{thumbs}</div></div>' if thumbs else ''}
      <section><h2>{b("Overview","รายละเอียดทัวร์")}</h2>{ov}</section>
      <section><h2>{b("Highlights","ไฮไลท์")}</h2><ul class="chk">{hi}</ul></section>
      <section><h2>{b("Itinerary","กำหนดการ")}</h2><ol class="tl tp-tl">{plan}</ol><p class="note-s">{b("Times are approximate.","เวลาเป็นเวลาโดยประมาณ")}</p></section>
      <section class="ie"><div><h2>{b("Included","ราคารวม")}</h2>{ul(t["inc"],"chk")}</div><div><h2>{b("Not included","ราคาไม่รวม")}</h2>{ul(t["exc"],"xx")}</div></section>
      <section><h2>{b("What to bring","สิ่งที่ควรเตรียม")}</h2>{ul(t["bring"],"dot")}</section>
      <section><h2>{b("Good to know","ข้อควรทราบ")}</h2>{ul(t["notes"],"dot")}</section>
      <section><h2>{b("FAQ","คำถามที่พบบ่อย")}</h2><div class="faq">{faq}</div></section>
    </div>
    <aside class="tp-side"><div class="bookbox">
      <div class="price"><small>{b("Price","ราคา")}</small><span data-price="{tid}">{b("Ask us","สอบถาม")}</span></div>
      <ul class="pp"><li>{b("Adult","ผู้ใหญ่")}<b data-price-ad="{tid}">{b("Ask us","สอบถาม")}</b></li><li>{b("Child","เด็ก")}<b data-price-ch="{tid}">{b("Ask us","สอบถาม")}</b></li></ul>
      <button class="btn co" type="button" data-book="tour:{tid}">{b("Book this tour","จองทัวร์นี้")}</button>
      <a class="btn wa" data-c="wa" href="https://wa.me/66817199504">{b("Ask on WhatsApp","สอบถามทาง WhatsApp")}</a>
      <p class="note-s">{b("No payment now. We reply with price and pick-up time to confirm.","ยังไม่ต้องชำระเงิน เราจะตอบกลับพร้อมราคาและเวลารับเพื่อยืนยัน")}</p>
    </div></aside>
  </div>
  <section class="tp-rel"><h2>{b("You may also like","ทัวร์อื่นที่น่าสนใจ")}</h2><div class="rels">{relh}</div></section>
</div>
</main>
<dialog class="lb" id="lb"><button type="button" class="x" aria-label="Close">×</button><img alt=""><p></p></dialog>
<footer id="ft"></footer>
<script src="assets/js/data.js"></script>
<script src="assets/js/app.js"></script>
<script>{{const d=document.getElementById("lb"),im=d.querySelector("img"),cp=d.querySelector("p");document.addEventListener("click",e=>{{const z=e.target.closest(".zoom");if(z){{const i=z.querySelector("img");im.src=i.src;im.alt=i.alt;cp.textContent=i.alt;d.showModal();return}}if(e.target===d||e.target.closest(".lb .x"))d.close()}})}}</script>
</body>
</html>
'''
for t in TOURS:
    open(R+f"tour-{t['id']}.html","w",encoding="utf-8").write(page(t))
print("ok", len(TOURS))
