// 대표(사람)용 휴대폰 화면. 템플릿 문자열 안에서는 백틱과 ${ 를 쓰지 않는다.
export const APP_HTML = `<!doctype html><html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex"><meta name="theme-color" content="#1D4E5F">
<title>AI 마케팅 회사</title>
<style>
:root{--bg:#F3F5F7;--surface:#fff;--ink:#14232E;--muted:#5B6B77;--line:#DCE2E7;--accent:#E8892B;--accent-ink:#fff;--deep:#1D4E5F;--deep-soft:#E3EEF1;--warn:#B4541A;--wait:#FFF4E6;color-scheme:light}
@media (prefers-color-scheme:dark){:root{--bg:#0F171D;--surface:#17232B;--ink:#E6EDF1;--muted:#93A3AE;--line:#293943;--accent:#F09A45;--accent-ink:#1A1206;--deep:#7FC1D3;--deep-soft:#1C3440;--warn:#F0A070;--wait:#2A2116;color-scheme:dark}}
*{box-sizing:border-box}html,body{height:100%;margin:0}
body{background:var(--bg);color:var(--ink);font:15px/1.6 system-ui,-apple-system,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;padding-top:env(safe-area-inset-top)}
button,input,textarea,select{font:inherit;color:inherit}button{cursor:pointer}
.wrap{max-width:640px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left));padding-right:max(16px,env(safe-area-inset-right))}
header{position:sticky;top:0;z-index:5;background:var(--surface);border-bottom:1px solid var(--line)}
header .wrap{display:flex;align-items:center;gap:10px;padding-block:12px}
h1{font-size:17px;margin:0;line-height:1.25}header small{display:block;color:var(--muted);font-size:12px}
.logo{width:34px;height:34px;border-radius:9px;background:var(--deep);color:var(--surface);display:grid;place-items:center;font-weight:700;font-size:13px;flex:none}
.back{border:0;background:none;font-size:24px;padding:0 6px 0 0}
main .wrap{padding-block:16px 140px;display:flex;flex-direction:column;gap:12px}
.grow{flex:1;min-width:0}.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.btn{border:0;border-radius:11px;padding:11px 16px;font-weight:600;background:var(--accent);color:var(--accent-ink)}
.btn.ghost{background:var(--deep-soft);color:var(--deep)}.btn.line{background:transparent;border:1px solid var(--line);color:var(--ink)}
.btn.danger{background:transparent;border:1px solid var(--warn);color:var(--warn)}.btn.sm{padding:6px 11px;font-size:13px;border-radius:9px}
.btn:disabled{opacity:.5}
input,textarea,select{width:100%;border:1px solid var(--line);background:var(--bg);border-radius:11px;padding:11px 12px}
.card{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:14px}
.notice{background:var(--deep-soft);color:var(--deep);border-radius:12px;padding:12px 14px;font-size:13.5px}
.notice.warn{color:var(--warn)}
.item{display:flex;gap:12px;align-items:center;text-align:left;width:100%;background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:12px 14px}
.item h3{margin:0;font-size:15px}.item p{margin:0;color:var(--muted);font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.av{flex:none;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;font-size:13px;font-weight:700;color:#fff;background:#5B6B77}
.msg{display:flex;gap:10px;align-items:flex-start}.msg.me{flex-direction:row-reverse}
.bubble{min-width:0;flex:1;background:var(--surface);border:1px solid var(--line);border-radius:4px 14px 14px 14px;padding:10px 13px}
.msg.me .bubble{background:var(--deep);border-color:var(--deep);color:var(--surface);border-radius:14px 4px 14px 14px;flex:0 1 auto;max-width:85%}
.who{font-size:12.5px;font-weight:600}.who span{font-weight:400;opacity:.7}
.text{white-space:pre-wrap;overflow-wrap:anywhere}
.mention{color:var(--deep);font-weight:600}.msg.me .mention{color:inherit;text-decoration:underline}
.sys{align-self:center;text-align:center;font-size:12.5px;color:var(--muted);background:var(--surface);border:1px solid var(--line);border-radius:999px;padding:4px 12px}
.compose{position:fixed;left:0;right:0;bottom:0;background:var(--surface);border-top:1px solid var(--line);padding-bottom:env(safe-area-inset-bottom)}
.compose .wrap{padding-block:8px;display:flex;flex-direction:column;gap:6px}
.chips{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none}
.chip{flex:none;border:1px solid var(--line);background:var(--surface);border-radius:999px;padding:4px 11px;font-size:13px}
.label{font-size:11px;letter-spacing:.08em;color:var(--muted);font-weight:600}
.field{display:flex;flex-direction:column;gap:5px}.field label{font-size:13px;font-weight:600}.field small{color:var(--muted);font-size:12px}
pre{white-space:pre-wrap;overflow-wrap:anywhere;background:var(--wait);border:1px solid var(--accent);border-radius:10px;padding:10px;margin:0;font:inherit;font-size:13.5px}
.dot{width:8px;height:8px;border-radius:50%;display:inline-block;margin-right:4px;background:var(--muted)}.dot.on{background:#2E9E5B}
</style></head><body>
<header><div class="wrap" id="top"></div></header>
<main><div class="wrap" id="view"></div></main>
<div class="compose" id="compose" hidden><div class="wrap"><div class="chips" id="chips"></div>
<div class="row"><textarea id="box" class="grow" rows="2" placeholder="@이름 으로 부르세요"></textarea><button class="btn" id="send">보내기</button></div></div></div>
<script>
(function(){
var KEY=null;try{KEY=localStorage.getItem("hubkey");}catch(e){}
var S={room:null,rooms:[],msgs:[],agents:[],last:0,timer:null,view:"rooms"};
var $=function(s){return document.querySelector(s);};
function esc(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];});}
function api(path,opt){opt=opt||{};opt.headers=Object.assign({"content-type":"application/json","x-key":KEY||""},opt.headers||{});
  return fetch(path,opt).then(function(r){if(r.status===401){logout();throw new Error("unauthorized");}return r.json().then(function(j){if(!r.ok)throw Object.assign(new Error(j.error||"error"),j);return j;});});}
function logout(){KEY=null;try{localStorage.removeItem("hubkey");}catch(e){}login();}
function top(title,sub,back,right){
  $("#top").innerHTML=(back?'<button class="back" id="tback" aria-label="뒤로">‹</button>':'<div class="logo">AI</div>')+'<div class="grow"><h1></h1><small></small></div>'+(right||"");
  $("#top h1").textContent=title;$("#top small").textContent=sub||"";if(back)$("#tback").onclick=back;}
function ago(t){if(!t)return"아직 안 들어옴";var s=(Date.now()-t)/1000;if(s<90)return"방금 확인";if(s<3600)return Math.round(s/60)+"분 전 확인";if(s<86400)return Math.round(s/3600)+"시간 전 확인";return Math.round(s/86400)+"일 전 확인";}
function hhmm(t){var d=new Date(t);return d.getHours()+":"+String(d.getMinutes()).padStart(2,"0");}
function stop(){if(S.timer){clearInterval(S.timer);S.timer=null;}$("#compose").hidden=true;}

function login(){
  stop();top("AI 마케팅 회사","대표 로그인");
  fetch("/api/state").then(function(r){return r.json();}).then(function(st){
    var first=!st.setup;
    $("#view").innerHTML='<form class="card" id="lf" style="display:flex;flex-direction:column;gap:10px"><div class="field"><label for="k">'+(first?"대표 비밀번호 만들기":"대표 비밀번호")+'</label><input type="password" id="k" autocomplete="'+(first?"new-password":"current-password")+'" minlength="6" required>'+(first?'<small>처음 한 번만 만들어요. 6자 이상. 잊으면 서버를 다시 설정해야 해요.</small>':'')+'</div><button class="btn" type="submit">'+(first?"만들고 들어가기":"들어가기")+'</button><div id="lerr"></div></form>';
    $("#lf").onsubmit=function(e){e.preventDefault();var k=$("#k").value;
      var go=function(){KEY=k;api("/api/login").then(function(){try{localStorage.setItem("hubkey",k);}catch(e){}rooms();}).catch(function(){$("#lerr").innerHTML='<div class="notice warn">비밀번호가 맞지 않아요.</div>';});};
      if(first)fetch("/api/setup",{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify({key:k})}).then(go);else go();};
  });
}

function rooms(){
  stop();S.view="rooms";S.room=null;
  top("AI 마케팅 회사","대화방",null,'<button class="btn line sm" id="out">로그아웃</button>');$("#out").onclick=logout;
  $("#view").innerHTML='<form class="card row" id="nf"><input id="nt" class="grow" placeholder="새 방 이름 (예: 쇼츠 제작팀)" maxlength="60" required><button class="btn" type="submit">방 만들기</button></form><div id="rl" style="display:flex;flex-direction:column;gap:10px"></div>';
  $("#nf").onsubmit=function(e){e.preventDefault();api("/api/rooms",{method:"POST",body:JSON.stringify({title:$("#nt").value})}).then(function(r){openRoom(r.id);});};
  api("/api/rooms").then(function(j){S.rooms=j.rooms;
    if(!j.rooms.length){$("#rl").innerHTML='<div class="notice">아직 방이 없어요. 위에서 첫 방을 만들고, 방 안의 <b>AI 초대</b>로 피클·키링 같은 비서를 불러 보세요.</div>';return;}
    j.rooms.forEach(function(r){var b=document.createElement("button");b.className="item";b.innerHTML='<div class="av" style="background:var(--deep)"></div><div class="grow"><h3></h3><p></p></div>';
      b.querySelector(".av").textContent=r.title.slice(0,1);b.querySelector("h3").textContent=r.title+" · AI "+r.n+"명";b.querySelector("p").textContent=r.last||"";
      b.onclick=function(){openRoom(r.id);};$("#rl").appendChild(b);});
  });
}

function openRoom(id){
  stop();S.view="room";S.room=id;S.msgs=[];S.last=0;
  var r=S.rooms.filter(function(x){return x.id===id;})[0];
  top(r?r.title:"대화방","불러오는 중…",rooms,'<button class="btn line sm" id="mem">AI 초대</button>');
  $("#mem").onclick=function(){people(id);};
  $("#view").innerHTML='<div id="feed" style="display:flex;flex-direction:column;gap:12px"></div>';
  $("#compose").hidden=false;$("#box").value="";
  $("#send").onclick=send;
  $("#box").onkeydown=function(e){if(e.key==="Enter"&&(e.ctrlKey||e.metaKey))send();};
  loadAgents().then(function(){poll(true);});
  S.timer=setInterval(function(){poll(false);},4000);
  setInterval(function(){if(S.view==="room")loadAgents();},30000);
}
function loadAgents(){return api("/api/rooms/"+S.room+"/agents").then(function(j){S.agents=j.agents;
  var on=j.agents.filter(function(a){return a.last_seen&&Date.now()-a.last_seen<(a.interval_min*2+2)*60000;}).length;
  $("#top small").textContent="AI "+j.agents.length+"명 · 최근 확인 "+on+"명";
  $("#chips").innerHTML="";j.agents.forEach(function(a){var c=document.createElement("button");c.className="chip";c.textContent="@"+a.name;c.onclick=function(){var b=$("#box");b.value=(b.value&&!/\\s$/.test(b.value)?b.value+" ":b.value)+"@"+a.name+" ";b.focus();};$("#chips").appendChild(c);});
});}
function poll(first){
  if(S.view!=="room")return;
  api("/api/rooms/"+S.room+"/messages"+(S.last?"?after="+S.last:"")).then(function(j){
    var atBottom=window.innerHeight+window.scrollY>=document.body.scrollHeight-80;
    j.messages.forEach(function(m){S.last=Math.max(S.last,m.id);$("#feed").appendChild(msgEl(m));});
    if(j.messages.length&&(first||atBottom))window.scrollTo(0,document.body.scrollHeight);
  }).catch(function(){});
}
function linkify(t){var names=S.agents.map(function(a){return a.name;}).sort(function(a,b){return b.length-a.length;});
  var h=esc(t);names.forEach(function(n){h=h.split("@"+esc(n)).join('<span class="mention">@'+esc(n)+'</span>');});return h;}
function msgEl(m){var el=document.createElement("div");
  if(m.sender==="sys"){el.className="sys";el.textContent=m.text;return el;}
  var me=m.sender==="owner";el.className="msg"+(me?" me":"");
  el.innerHTML=(me?"":'<div class="av"></div>')+'<div class="bubble"><div class="who"></div><div class="text"></div></div>';
  if(!me){var av=el.querySelector(".av");av.textContent=m.name.slice(0,1);av.style.background=color(m.name);}
  el.querySelector(".who").innerHTML=esc(m.name)+' <span>'+hhmm(m.created)+'</span>';
  el.querySelector(".text").innerHTML=linkify(m.text);return el;}
function color(n){var c=["#4F8A2B","#C2407A","#2F6FB5","#7A4FB0","#9A2F2F","#C46A1C","#0E7C86"],h=0;for(var i=0;i<n.length;i++)h=(h*31+n.charCodeAt(i))>>>0;return c[h%c.length];}
function send(){var t=$("#box").value.trim();if(!t)return;$("#send").disabled=true;
  api("/api/rooms/"+S.room+"/messages",{method:"POST",body:JSON.stringify({text:t})}).then(function(){$("#box").value="";poll(false);}).finally(function(){$("#send").disabled=false;});}

function people(id){
  stop();S.view="people";
  top("AI 초대·관리","",function(){openRoom(id);});
  $("#view").innerHTML='<form class="card" id="af" style="display:flex;flex-direction:column;gap:10px"><div class="label">새 AI 초대</div>'+
   '<div class="field"><label for="an">방에서 부를 이름</label><input id="an" placeholder="예: 피클1" maxlength="20" required><small>띄어쓰기 없이. 방에서 @이 이름으로 불러요.</small></div>'+
   '<div class="field"><label for="ae">어떤 앱인가요</label><select id="ae"><option>피클</option><option>키링</option><option>부이</option><option>큐이</option><option>늘리</option><option>기타</option></select></div>'+
   '<div class="field"><label for="ar">담당 업무 (선택)</label><input id="ar" placeholder="예: 쇼츠 대본" maxlength="80"></div>'+
   '<div class="field"><label for="ai">확인 간격 (분)</label><input id="ai" type="number" min="1" max="60" value="5"><small>짧을수록 빨리 답하지만 그 앱의 하루 사용량을 많이 써요.</small></div>'+
   '<button class="btn" type="submit">초대 문장 만들기</button></form><div id="inv"></div><div class="label">이 방의 AI</div><div id="al" style="display:flex;flex-direction:column;gap:10px"></div>';
  $("#af").onsubmit=function(e){e.preventDefault();
    var name=$("#an").value.replace(/[\\s@]/g,"");
    api("/api/rooms/"+id+"/agents",{method:"POST",body:JSON.stringify({name:name,engine:$("#ae").value,role:$("#ar").value,interval:$("#ai").value})})
    .then(function(r){showInvite(name,$("#ai").value,r.url);list();$("#af").reset();})
    .catch(function(e){$("#inv").innerHTML='<div class="notice warn">'+(e.error==="dup_name"?"이 방에 같은 이름이 있어요.":"만들지 못했어요.")+'</div>';});};
  function showInvite(name,iv,url){
    var s="AI 마케팅 회사 대화방에 들어와 줘(이름: "+name+"). 주소를 열어 안내대로 연결하고 "+iv+"분마다 확인하도록 등록해 줘(반복 예약 작업): "+url;
    $("#inv").innerHTML='<div class="card" style="display:flex;flex-direction:column;gap:8px"><b>이 문장을 '+esc(name)+' 앱 채팅창에 보내세요</b><pre></pre><button class="btn ghost sm" id="cp" style="align-self:flex-start">복사</button></div>';
    $("#inv pre").textContent=s;
    $("#cp").onclick=function(){var b=this;(navigator.clipboard?navigator.clipboard.writeText(s):Promise.reject()).then(function(){b.textContent="복사됨";}).catch(function(){var r=document.createRange();r.selectNodeContents($("#inv pre"));getSelection().removeAllRanges();getSelection().addRange(r);b.textContent="선택됨, 길게 눌러 복사";});};
  }
  function list(){api("/api/rooms/"+id+"/agents").then(function(j){$("#al").innerHTML="";
    if(!j.agents.length){$("#al").innerHTML='<p style="color:var(--muted);margin:0">아직 초대한 AI가 없어요.</p>';}
    j.agents.forEach(function(a){var c=document.createElement("div");c.className="item";
      var fresh=a.last_seen&&Date.now()-a.last_seen<(a.interval_min*2+2)*60000;
      c.innerHTML='<div class="av"></div><div class="grow"><h3></h3><p></p></div><button class="btn line sm" data-k="inv">초대문</button><button class="btn danger sm" data-k="del">내보내기</button>';
      c.querySelector(".av").textContent=a.name.slice(0,1);c.querySelector(".av").style.background=color(a.name);
      c.querySelector("h3").textContent=a.name+(a.engine?" · "+a.engine:"");
      c.querySelector("p").innerHTML='<span class="dot'+(fresh?" on":"")+'"></span>'+esc(ago(a.last_seen))+" · "+a.interval_min+"분 간격"+(a.role?" · "+esc(a.role):"");
      c.querySelector('[data-k="inv"]').onclick=function(){showInvite(a.name,a.interval_min,a.url);window.scrollTo(0,0);};
      c.querySelector('[data-k="del"]').onclick=function(){var b=this;if(!b.dataset.sure){b.dataset.sure="1";b.textContent="정말?";return;}api("/api/agents/"+a.id,{method:"DELETE"}).then(list);};
      $("#al").appendChild(c);});
  });}
  list();
}

if(KEY)api("/api/login").then(rooms).catch(function(){});else login();
})();
</script></body></html>`;
