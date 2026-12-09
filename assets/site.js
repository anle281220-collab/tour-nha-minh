{
const f=document.getElementById("f");
if(f){
 const $=id=>document.getElementById(id);
 const pre=new URLSearchParams(location.search).get("tour");
 if(pre&&[...$("ft").options].some(o=>o.value==pre))$("ft").value=pre;
 f.addEventListener("submit",e=>{
  e.preventDefault();
  const n=$("fn").value.trim(),ph=$("fp").value.replace(/\D/g,"");
  if(!n){$("fe").textContent="Vui lòng nhập họ tên.";$("fn").focus();return}
  if(!/^0\d{9}$/.test(ph)){$("fe").textContent="Số điện thoại cần 10 chữ số, bắt đầu bằng 0.";$("fp").focus();return}
  $("fe").textContent="";
  const sel=$("ft").selectedOptions[0];
  const msg=`Chào ${f.dataset.brand}, mình là ${n} (${ph}).\nTour: ${$("ft").value?sel.textContent:"chưa chọn, nhờ tư vấn"}\nNgày đi: ${$("fd").value||"chưa rõ"}\nSố người: ${$("fa").value} người lớn, ${$("fk").value} trẻ em\nNgân sách: ${$("fb").value}\nGhi chú: ${$("fm").value.trim()||"không"}`;
  const box=$("okbox");box.innerHTML="";
  const d=document.createElement("div");d.className="ok";
  d.innerHTML='<h2>Đã ghi nhận, cảm ơn bạn!</h2><p>Người tư vấn sẽ liên hệ trong giờ làm việc. Muốn nhanh hơn, gửi luôn tin nhắn dưới đây qua Zalo:</p><pre></pre><div style="display:flex;gap:10px;flex-wrap:wrap"><button class="btn" type="button">Chép tin nhắn</button><a class="btn zalo" rel="nofollow">Mở Zalo</a></div>';
  d.querySelector("pre").textContent=msg;d.querySelector("a").href=f.dataset.zalo;
  d.querySelector("button").addEventListener("click",async ev=>{try{await navigator.clipboard.writeText(msg);ev.target.textContent="Đã chép"}catch(_){ev.target.textContent="Hãy bôi đen và chép tay"}});
  box.appendChild(d);box.scrollIntoView({behavior:"smooth"});
 });
}
}
