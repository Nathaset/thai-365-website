/* Thai365 site content — edit programs, packages, transfers and contact here.
   price: number in THB per adult (shown as "from ฿…"), or null to show "Ask for price". */
window.T365 = {
  contact: {
    company: "THAI 365 CO., LTD.",
    phone: "+66 81 719 9504",
    whatsapp: "66817199504",
    email: "info@pahholiday.com",
    address: { en: "48/188 Moo 5, Kathu, Phuket 83120, Thailand", th: "48/188 หมู่ 5 ต.กะทู้ อ.กะทู้ จ.ภูเก็ต 83120" },
    map: "https://www.google.com/maps/search/?api=1&query=48%2F188+Moo+5+Kathu+Phuket+83120"
  },

  areas: [
    { id: "phuket", img: "phuket", en: "Phuket", th: "ภูเก็ต",
      blurb: { en: "Island hops, beaches and the old town", th: "เที่ยวเกาะ ชายหาด และเมืองเก่า" } },
    { id: "phangnga", img: "phangnga-bay", en: "Phang Nga", th: "พังงา",
      blurb: { en: "James Bond Island, sea caves, Similan", th: "เกาะเจมส์บอนด์ ถ้ำทะเล สิมิลัน" } },
    { id: "krabi", img: "railay", en: "Krabi", th: "กระบี่",
      blurb: { en: "Limestone cliffs and the 4 Islands", th: "หน้าผาหินปูนและทะเลสี่เกาะ" } }
  ],

  tours: [
    { id: "phiphi", area: "phuket", img: "phiphi", price: null, top: true,
      name: { en: "Phi Phi Islands & Maya Bay by speedboat", th: "เกาะพีพี อ่าวมาหยา โดยเรือสปีดโบ๊ท" },
      dur: { en: "Full day", th: "เต็มวัน" },
      hi: { en: ["Maya Bay", "Pileh Lagoon", "Viking Cave", "Snorkelling", "Lunch on Phi Phi Don"],
            th: ["อ่าวมาหยา", "อ่าวปิเละ", "ถ้ำไวกิ้ง", "ดำน้ำตื้น", "อาหารกลางวันที่เกาะพีพีดอน"] } },
    { id: "jamesbond", area: "phangnga", img: "jamesbond", price: null, top: true,
      name: { en: "James Bond Island by speedboat", th: "เกาะเจมส์บอนด์ โดยเรือสปีดโบ๊ท" },
      dur: { en: "Full day", th: "เต็มวัน" },
      hi: { en: ["Khao Tapu", "Canoe at Panak & Hong", "Panyee floating village", "Lunch"],
            th: ["เขาตะปู", "พายแคนูเกาะปันหยัก-เกาะห้อง", "หมู่บ้านเกาะปันหยี", "อาหารกลางวัน"] } },
    { id: "similan", area: "phangnga", img: "similan", price: null, top: true,
      name: { en: "Similan Islands by speedboat", th: "หมู่เกาะสิมิลัน โดยเรือสปีดโบ๊ท" },
      dur: { en: "Full day · mid-Oct to mid-May", th: "เต็มวัน · กลาง ต.ค. – กลาง พ.ค." },
      hi: { en: ["Sail Rock viewpoint", "Clear-water snorkelling", "White-sand beaches", "Lunch"],
            th: ["จุดชมวิวหินเรือใบ", "ดำน้ำน้ำใส", "หาดทรายขาว", "อาหารกลางวัน"] } },
    { id: "krabi4", area: "krabi", img: "krabi4", price: null, top: true,
      name: { en: "Krabi 4 Islands by speedboat", th: "ทะเลกระบี่ 4 เกาะ โดยเรือสปีดโบ๊ท" },
      dur: { en: "Full day", th: "เต็มวัน" },
      hi: { en: ["Poda Island", "Chicken Island", "Tup sandbar", "Phra Nang Cave Beach"],
            th: ["เกาะปอดะ", "เกาะไก่", "ทะเลแหวก เกาะทับ", "หาดถ้ำพระนาง"] } },
    { id: "hong", area: "krabi", img: "krabi", price: null,
      name: { en: "Hong Islands by speedboat", th: "หมู่เกาะห้อง โดยเรือสปีดโบ๊ท" },
      dur: { en: "Full day", th: "เต็มวัน" },
      hi: { en: ["Hong Lagoon", "Lading Island", "Paradise Island", "Snorkelling", "Lunch"],
            th: ["ลากูนเกาะห้อง", "เกาะลาดิง", "เกาะพาราไดซ์", "ดำน้ำตื้น", "อาหารกลางวัน"] } },
    { id: "phangngabay", area: "phangnga", img: "phangnga", price: null,
      name: { en: "Phang Nga Bay by big boat & sea canoe", th: "อ่าวพังงา เรือใหญ่และพายแคนู" },
      dur: { en: "Full day", th: "เต็มวัน" },
      hi: { en: ["Relaxed big-boat cruise", "Sea-canoe through caves", "James Bond Island", "Lunch on board"],
            th: ["ล่องเรือใหญ่สบายๆ", "พายแคนูลอดถ้ำ", "เกาะเจมส์บอนด์", "อาหารกลางวันบนเรือ"] } },
    { id: "khai", area: "phuket", img: "khai", price: null,
      name: { en: "Khai Islands by speedboat", th: "เกาะไข่ โดยเรือสปีดโบ๊ท" },
      dur: { en: "Half day", th: "ครึ่งวัน" },
      hi: { en: ["White-sand islands", "Snorkelling with fish", "Short boat ride", "Good for families"],
            th: ["เกาะหาดทรายขาว", "ดำน้ำดูปลา", "นั่งเรือไม่ไกล", "เหมาะกับครอบครัว"] } },
    { id: "city", area: "phuket", img: "citytour", price: null,
      name: { en: "Phuket city tour", th: "ทัวร์เมืองภูเก็ต" },
      dur: { en: "Half day", th: "ครึ่งวัน" },
      hi: { en: ["Big Buddha", "Wat Chalong", "Old Town", "Karon viewpoint"],
            th: ["พระใหญ่", "วัดฉลอง", "ย่านเมืองเก่า", "จุดชมวิวกะรน"] } }
  ],

  packages: [
    { id: "p3", img: "resort", price: null,
      name: { en: "Phuket Island Escape", th: "ภูเก็ตไอส์แลนด์" },
      len: { en: "3 days 2 nights", th: "3 วัน 2 คืน" },
      days: { en: ["Airport pick-up to your hotel", "Phi Phi Islands & Maya Bay by speedboat", "Phuket city tour, then airport drop-off"],
              th: ["รับจากสนามบินส่งโรงแรม", "เกาะพีพี อ่าวมาหยา โดยเรือสปีดโบ๊ท", "ทัวร์เมืองภูเก็ต แล้วส่งสนามบิน"] } },
    { id: "p4", img: "pileh", price: null,
      name: { en: "Andaman Highlights", th: "ไฮไลท์อันดามัน" },
      len: { en: "4 days 3 nights", th: "4 วัน 3 คืน" },
      days: { en: ["Airport pick-up to your hotel", "Phi Phi Islands & Maya Bay by speedboat", "James Bond Island by speedboat", "Airport drop-off"],
              th: ["รับจากสนามบินส่งโรงแรม", "เกาะพีพี อ่าวมาหยา โดยเรือสปีดโบ๊ท", "เกาะเจมส์บอนด์ โดยเรือสปีดโบ๊ท", "ส่งสนามบิน"] } },
    { id: "p5", img: "sandbar", price: null,
      name: { en: "Phuket & Krabi", th: "ภูเก็ต – กระบี่" },
      len: { en: "5 days 4 nights", th: "5 วัน 4 คืน" },
      days: { en: ["Phuket airport pick-up to your hotel", "Phi Phi Islands & Maya Bay by speedboat", "Transfer Phuket to Krabi (Ao Nang)", "Krabi 4 Islands by speedboat", "Drop-off at Krabi or Phuket airport"],
              th: ["รับจากสนามบินภูเก็ตส่งโรงแรม", "เกาะพีพี อ่าวมาหยา โดยเรือสปีดโบ๊ท", "รถรับส่งภูเก็ต – กระบี่ (อ่าวนาง)", "ทะเลกระบี่ 4 เกาะ โดยเรือสปีดโบ๊ท", "ส่งสนามบินกระบี่หรือภูเก็ต"] } }
  ],

  routes: [
    { en: "Phuket Airport (HKT) ↔ Patong · Kata · Karon", th: "สนามบินภูเก็ต ↔ ป่าตอง · กะตะ · กะรน", note: "" },
    { en: "Hotel ↔ Rassada · Royal Phuket Marina · Boat Lagoon", th: "โรงแรม ↔ รัษฎา · รอยัลภูเก็ตมารีน่า · โบ๊ทลากูน", note: "" },
    { en: "Phuket ↔ Khao Lak", th: "ภูเก็ต ↔ เขาหลัก", note: "~1.5 h" },
    { en: "Phuket ↔ Krabi · Ao Nang", th: "ภูเก็ต ↔ กระบี่ · อ่าวนาง", note: "~3 h" },
    { en: "Hourly hire with driver", th: "เหมารถรายชั่วโมงพร้อมคนขับ", note: "" }
  ],

  /* seats are a guide; they depend on luggage */
  vehicles: [
    { en: "Car / Sedan", th: "รถเก๋ง", pax: "1–3" },
    { en: "SUV", th: "รถ SUV", pax: "1–4" },
    { en: "Toyota Alphard", th: "Toyota Alphard", pax: "1–4" },
    { en: "Benz Vito", th: "Benz Vito", pax: "1–6" },
    { en: "VIP van", th: "รถตู้ VIP", pax: "1–7" },
    { en: "Van", th: "รถตู้", pax: "1–9" },
    { en: "Benz Sprinter", th: "Benz Sprinter", pax: "1–12" },
    { en: "Coach", th: "รถบัส", pax: "20–45" }
  ]
};
