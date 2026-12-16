/* Thai365 shared page code: language, header/footer, cards, booking. Content lives in data.js. */
{
const D = window.T365, C = D.contact, html = document.documentElement;
const page = document.body.dataset.page || "";
let L = "en";
try { L = localStorage.getItem("t365l") || ((navigator.language || "").startsWith("th") ? "th" : "en"); } catch (e) {}
const t = o => o == null ? "" : (typeof o === "string" ? o : (o[L] ?? o.en));
const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const b = (en, th) => `<span lang="en">${en}</span><span lang="th">${th}</span>`;
const img = n => `assets/img/${n}.webp`;
const area = id => D.areas.find(a => a.id === id);
const priceHTML = p => p
  ? `<div class="price"><small>${b("from", "เริ่มต้น")}</small>฿${Number(p).toLocaleString()}</div>`
  : `<div class="price"><small>${b("Price", "ราคา")}</small>${b("Ask us", "สอบถาม")}</div>`;
const waLink = txt => `https://wa.me/${C.whatsapp}${txt ? "?text=" + encodeURIComponent(txt) : ""}`;

/* header, mobile nav, footer, action bar */
const NAV = [["index", "index.html", "Home", "หน้าแรก"], ["tours", "tours.html", "Tours", "ทัวร์"], ["transfers", "transfers.html", "Transfers", "รถรับส่ง"], ["packages", "packages.html", "Packages", "แพ็กเกจ"], ["contact", "contact.html", "Contact us", "ติดต่อเรา"]];
const navLinks = NAV.map(([k, h, en, th]) => `<a href="${h}"${k === page ? ' aria-current="page"' : ""}>${b(en, th)}</a>`).join("");
const hd = document.getElementById("hd");
if (hd) hd.outerHTML = `<header class="hd"><div class="wrap">
  <a class="logo" href="index.html"><img src="logo.webp" alt="Thai365" width="140" height="40"></a>
  <nav class="nav" aria-label="Main">${navLinks}</nav>
  <div class="lang" role="group" aria-label="Language"><button type="button" data-l="en">EN</button><button type="button" data-l="th">ไทย</button></div>
  <button class="btn co sm" type="button" data-book="">${b("Book now", "จองเลย")}</button>
</div></header><nav class="mnav" aria-label="Main">${navLinks}</nav>`;

const ft = document.getElementById("ft");
if (ft) ft.outerHTML = `<footer class="ft-main"><div class="wrap">
  <div><a class="logo" href="index.html"><img src="logo.webp" alt="Thai365" width="140" height="44"></a>
    <p>${b("Day tours, transfers and holiday packages in Phuket, Phang Nga and Krabi — run by a local team.", "ทัวร์รายวัน รถรับส่ง และแพ็กเกจเที่ยว ภูเก็ต พังงา กระบี่ ดูแลโดยทีมงานท้องถิ่น")}</p></div>
  <div><h3>${b("Explore", "เมนู")}</h3><ul>${NAV.map(([, h, en, th]) => `<li><a href="${h}">${b(en, th)}</a></li>`).join("")}<li><a href="agents.html">${b("For travel agents", "สำหรับเอเยนต์")}</a></li></ul></div>
  <div><h3>${b("Contact", "ติดต่อ")}</h3><ul>
    <li><a href="tel:${C.phone.replace(/\s/g, "")}">${C.phone}</a></li>
    <li><a href="${waLink()}">WhatsApp</a></li>
    <li><a href="mailto:${C.email}">${C.email}</a></li>
    <li>${b(C.address.en, C.address.th)}</li></ul></div>
  <p class="cp">© ${new Date().getFullYear()} ${C.company}</p>
</div></footer>
<div class="mbar"><a class="btn wa" href="${waLink()}">WhatsApp</a><button class="btn co" type="button" data-book="">${b("Book now", "จองเลย")}</button></div>`;

/* language */
function setL(l) {
  L = l === "th" ? "th" : "en";
  html.dataset.l = L; html.lang = L;
  document.querySelectorAll(".lang button").forEach(x => x.setAttribute("aria-pressed", x.dataset.l === L));
  try { localStorage.setItem("t365l", L); } catch (e) {}
  render();
}
document.addEventListener("click", e => { const x = e.target.closest(".lang button"); if (x) setL(x.dataset.l); });

/* cards */
const tourCard = x => `<article class="card" data-area="${x.area}">
  <a class="ph-i" href="tour-${x.id}.html"><img src="${img(x.img)}" alt="${esc(t(x.name))}" loading="lazy" width="800" height="600"><span class="tag">${esc(t(area(x.area)))}</span></a>
  <div class="bd"><h3><a href="tour-${x.id}.html">${esc(t(x.name))}</a></h3><div class="meta">${esc(t(x.dur))} · ${b("Hotel transfer", "รับ-ส่งโรงแรม")}</div>
  <ul>${t(x.hi).map(h => `<li>${esc(h)}</li>`).join("")}</ul>
  <div class="ft">${priceHTML(x.price)}<span class="cta2"><a class="btn ln sm" href="tour-${x.id}.html">${b("Details", "รายละเอียด")}</a><button class="btn co sm" type="button" data-book="tour:${x.id}">${b("Book", "จอง")}</button></span></div></div></article>`;
const pkgCard = x => `<article class="card pkg">
  <div class="ph-i"><img src="${img(x.img)}" alt="${esc(t(x.name))}" loading="lazy" width="800" height="600"><span class="tag">${esc(t(x.len))}</span></div>
  <div class="bd"><h3>${esc(t(x.name))}</h3>
  <ol class="days">${t(x.days).map((d, i) => `<li><b>${b("Day", "วันที่")} ${i + 1}</b>${esc(d)}</li>`).join("")}</ol>
  <div class="meta">${b("Hotel: your choice — we can quote with or without", "โรงแรม: เลือกได้ เสนอราคาแบบรวมหรือไม่รวมที่พักก็ได้")}</div>
  <div class="ft">${priceHTML(x.price)}<button class="btn co sm" type="button" data-book="package:${x.id}">${b("Book", "จอง")}</button></div></div></article>`;

let filter = (location.hash || "").slice(1);
function render() {
  document.querySelectorAll("[data-list]").forEach(el => {
    const k = el.dataset.list;
    if (k === "tours") {
      let list = D.tours;
      if (el.dataset.top) list = list.filter(x => x.top);
      else if (filter && area(filter)) list = list.filter(x => x.area === filter);
      el.innerHTML = list.map(tourCard).join("");
    }
    if (k === "packages") el.innerHTML = D.packages.slice(0, +el.dataset.max || 99).map(pkgCard).join("");
    if (k === "areas") el.innerHTML = D.areas.map(a => `<a class="area" href="tours.html#${a.id}"><img src="${img(a.img)}" alt="${esc(t(a))}" loading="lazy"><span class="tx"><b>${esc(t(a))}</b>${esc(t(a.blurb))}<em>${(n => `${n} ${b(n === 1 ? "tour" : "tours", "ทัวร์")}`)(D.tours.filter(x => x.area === a.id).length)}</em></span></a>`).join("");
    if (k === "routes") el.innerHTML = D.routes.map(r => `<li><span>${esc(t(r))}</span>${r.note ? `<em>${esc(r.note)}</em>` : ""}</li>`).join("");
    if (k === "vehicles") el.innerHTML = D.vehicles.map(v => `<li><b>${esc(t(v))}</b><span>${esc(v.pax)} ${b("seats", "ที่นั่ง")}</span></li>`).join("");
  });
  const baht = v => v ? "฿" + Number(v).toLocaleString() : b("Ask us", "สอบถาม");
  document.querySelectorAll("[data-price]").forEach(el => { const x = D.tours.find(y => y.id === el.dataset.price); if (x) el.innerHTML = x.price ? b("from ", "เริ่มต้น ") + baht(x.price) : baht(); });
  document.querySelectorAll("[data-price-ad]").forEach(el => { const x = D.tours.find(y => y.id === el.dataset.priceAd); if (x) el.innerHTML = baht(x.adult ?? x.price); });
  document.querySelectorAll("[data-price-ch]").forEach(el => { const x = D.tours.find(y => y.id === el.dataset.priceCh); if (x) el.innerHTML = baht(x.child); });
  document.querySelectorAll(".chips[data-filter] button").forEach(x => x.setAttribute("aria-pressed", (x.dataset.f || "") === (area(filter) ? filter : "")));
  fillItems();
  const qs = document.querySelector("#qb select");
  if (qs) { const v = qs.value; qs.innerHTML = D.tours.map(x => `<option value="${x.id}">${esc(t(x.name))}</option>`).join(""); if (v) qs.value = v; }
}
document.addEventListener("click", e => {
  const x = e.target.closest(".chips[data-filter] button"); if (!x) return;
  filter = x.dataset.f || "";
  history.replaceState(null, "", filter ? "#" + filter : location.pathname);
  render();
});
window.addEventListener("hashchange", () => { filter = location.hash.slice(1); render(); });

/* booking dialog */
const dlg = document.createElement("dialog");
dlg.className = "bk"; dlg.setAttribute("aria-labelledby", "bkT");
dlg.innerHTML = `<div class="top"><h2 id="bkT">${b("Book with Thai365", "จองกับ Thai365")}</h2><button class="x" type="button" aria-label="Close" data-x>×</button></div>
<form id="bkF" name="booking" method="POST" data-netlify="true" netlify-honeypot="bot-field">
  <input type="hidden" name="form-name" value="booking"><input type="hidden" name="lang" id="bkLang">
  <p class="hp"><label>Leave empty <input name="bot-field"></label></p>
  <div class="f"><label for="bkKind">${b("I want to book", "ต้องการจอง")}</label><select id="bkKind" name="kind"><option value="tour">Tour</option><option value="transfer">Transfer</option><option value="package">Package</option></select></div>
  <div class="f"><label for="bkItem">${b("Which one", "รายการ")}</label><select id="bkItem" name="item"></select></div>
  <div class="f"><label for="bkDate">${b("Date", "วันที่")}</label><input id="bkDate" name="date" type="date" required></div>
  <div class="f"><label for="bkPax">${b("Adults / children", "ผู้ใหญ่ / เด็ก")}</label><div style="display:flex;gap:8px"><input id="bkPax" name="adults" type="number" min="1" value="2" aria-label="Adults"><input id="bkKids" name="children" type="number" min="0" value="0" aria-label="Children"></div></div>
  <div class="f w2"><label for="bkHotel">${b("Hotel or pick-up point", "โรงแรม / จุดรับ")}</label><input id="bkHotel" name="pickup" autocomplete="off"></div>
  <div class="f"><label for="bkName">${b("Your name", "ชื่อ")}</label><input id="bkName" name="name" autocomplete="name" required></div>
  <div class="f"><label for="bkPhone">${b("WhatsApp / phone", "WhatsApp / เบอร์โทร")}</label><input id="bkPhone" name="phone" type="tel" autocomplete="tel" required></div>
  <div class="f w2"><label for="bkMail">${b("Email", "อีเมล")}</label><input id="bkMail" name="email" type="email" autocomplete="email"></div>
  <div class="f w2"><label for="bkNote">${b("Anything else? (flight no., private boat, special needs)", "รายละเอียดเพิ่มเติม (เที่ยวบิน เรือเหมาลำ ความต้องการพิเศษ)")}</label><textarea id="bkNote" name="notes"></textarea></div>
  <p class="note">${b("No payment now. We reply with price and pick-up time to confirm.", "ยังไม่ต้องชำระเงิน เราจะติดต่อกลับพร้อมราคาและเวลารับเพื่อยืนยัน")}</p>
  <div class="acts"><button class="btn co" type="submit">${b("Send booking request", "ส่งคำขอจอง")}</button><a class="btn wa" id="bkWa" href="#">${b("Send on WhatsApp", "ส่งทาง WhatsApp")}</a></div>
  <p class="note" id="bkErr" role="alert"></p>
</form>
<div class="ok" id="bkOk" hidden><h3>${b("Thank you — request sent", "ขอบคุณครับ ส่งคำขอแล้ว")}</h3><p>${b("We'll contact you soon to confirm price and pick-up time.", "ทีมงานจะติดต่อกลับเพื่อยืนยันราคาและเวลารับโดยเร็ว")}</p><button class="btn se" type="button" data-x>${b("Close", "ปิด")}</button></div>`;
document.body.appendChild(dlg);
const $ = id => document.getElementById(id);
const F = $("bkF");
function fillItems(sel) {
  const KN = { tour: ["Tour", "ทัวร์"], transfer: ["Transfer", "รถรับส่ง"], package: ["Package", "แพ็กเกจ"] };
  [...$("bkKind").options].forEach(o => o.textContent = KN[o.value][L === "th" ? 1 : 0]);
  const k = $("bkKind").value, cur = sel ?? $("bkItem").value;
  const opts = k === "tour" ? D.tours.map(x => [x.id, t(x.name)])
    : k === "package" ? D.packages.map(x => [x.id, `${t(x.name)} · ${t(x.len)}`])
    : D.routes.map((r, i) => ["r" + i, t(r)]).concat([["other", L === "th" ? "เส้นทางอื่น (ระบุด้านล่าง)" : "Other route (tell us below)"]]);
  $("bkItem").innerHTML = opts.map(([v, n]) => `<option value="${esc(v)}">${esc(n)}</option>`).join("");
  if (opts.some(o => o[0] === cur)) $("bkItem").value = cur;
  waUpd();
}
function summary() {
  const v = n => (F.elements[n].value || "").trim();
  return [`Thai365 booking request`, `${$("bkKind").selectedOptions[0].textContent}: ${$("bkItem").selectedOptions[0]?.textContent || ""}`,
    `Date: ${v("date")}`, `Adults: ${v("adults")}  Children: ${v("children")}`, `Pick-up: ${v("pickup")}`,
    `Name: ${v("name")}`, `Phone: ${v("phone")}`, `Email: ${v("email")}`, v("notes") ? `Notes: ${v("notes")}` : ""].filter(Boolean).join("\n");
}
function waUpd() { $("bkWa").href = waLink(summary()); }
$("bkKind").addEventListener("change", () => fillItems(""));
F.addEventListener("input", waUpd);
function openBook(spec) {
  const [k, id] = (spec || "").split(":");
  $("bkKind").value = ["tour", "transfer", "package"].includes(k) ? k : (page === "transfers" ? "transfer" : page === "packages" ? "package" : "tour");
  fillItems(id || "");
  const d = new Date(); d.setDate(d.getDate() + 1);
  $("bkDate").min = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
  F.hidden = false; $("bkOk").hidden = true; $("bkErr").textContent = "";
  if (dlg.showModal) dlg.showModal(); else dlg.setAttribute("open", "");
}
document.addEventListener("click", e => {
  const o = e.target.closest("[data-book]"); if (o) { e.preventDefault(); openBook(o.dataset.book); return; }
  if (e.target.closest("[data-x]") || e.target === dlg) dlg.close ? dlg.close() : dlg.removeAttribute("open");
});
F.addEventListener("submit", async e => {
  e.preventDefault();
  $("bkLang").value = L;
  const btn = F.querySelector("[type=submit]"); btn.disabled = true;
  try {
    const r = await fetch("/", { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" }, body: (() => { const q = new URLSearchParams(new FormData(F)); q.set("item", $("bkItem").selectedOptions[0]?.textContent || q.get("item")); q.set("kind", $("bkKind").selectedOptions[0]?.textContent || q.get("kind")); return q.toString(); })() });
    if (!r.ok) throw new Error(r.status);
    F.hidden = true; $("bkOk").hidden = false; F.reset(); fillItems("");
  } catch (err) {
    $("bkErr").textContent = L === "th" ? "ส่งไม่สำเร็จ กรุณากด “ส่งทาง WhatsApp” หรือโทร " + C.phone : "Couldn't send. Please use “Send on WhatsApp” or call " + C.phone;
  } finally { btn.disabled = false; }
});

/* quick booking widget on home */
const q = $("qb");
if (q) {
  q.addEventListener("submit", e => {
    e.preventDefault();
    openBook("tour:" + q.querySelector("select").value);
    $("bkDate").value = q.querySelector("[type=date]").value;
    $("bkPax").value = q.querySelector("[type=number]").value || 2;
    waUpd();
  });
}

/* contact page form */
document.querySelectorAll("[data-c]").forEach(el => {
  const k = el.dataset.c;
  if (k === "phone") { el.href = "tel:" + C.phone.replace(/\s/g, ""); el.textContent = C.phone; }
  if (k === "email") { el.href = "mailto:" + C.email; el.textContent = C.email; }
  if (k === "wa") el.href = waLink();
  if (k === "map") el.href = C.map;
});

setL(L);
}
