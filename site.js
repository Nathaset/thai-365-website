
(function(){
  var html=document.documentElement;
  function setL(l){html.setAttribute("data-l",l);html.lang=l==="th"?"th":"en";document.getElementById("lEN").setAttribute("aria-pressed",l!=="th");document.getElementById("lTH").setAttribute("aria-pressed",l==="th");try{localStorage.setItem("t365l",l)}catch(e){}}
  var saved="en";try{saved=localStorage.getItem("t365l")||((navigator.language||"").indexOf("th")===0?"th":"en")}catch(e){}
  setL(saved);
  document.querySelectorAll(".lang button").forEach(function(b){b.addEventListener("click",function(){setL(b.dataset.l)})});
  function v(id){return (document.getElementById(id).value||"").trim()}
  function text(){return ["Quote request — Thai365","Name/company: "+v("qName"),"Email: "+v("qMail"),"Service: "+v("qType"),"Travel date: "+v("qDate"),"Pax: "+v("qPax"),"Hotel: "+v("qHotel"),"","Details:",v("qMsg")].join("\n")}
  function upd(){document.getElementById("qSend").href="mailto:info@pahholiday.com?subject="+encodeURIComponent("Quote request · "+v("qType")+(v("qDate")?" · "+v("qDate"):""))+"&body="+encodeURIComponent(text())}
  if(!document.getElementById("qf"))return;
  document.getElementById("qf").addEventListener("input",upd);upd();
  document.getElementById("qf").addEventListener("submit",function(e){e.preventDefault()});
  var msg=document.getElementById("fmsg");
  document.getElementById("qCopy").addEventListener("click",function(){var t=text();if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(function(){msg.textContent=html.getAttribute("data-l")==="th"?"คัดลอกแล้ว วางในอีเมลหรือ LINE ได้เลย":"Copied. Paste it into email or chat."},function(){var a=document.getElementById("qMsg");a.focus();a.select();msg.textContent="Select the details and copy manually."})}});
})();
