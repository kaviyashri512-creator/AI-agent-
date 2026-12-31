async function api(path,opts={}){const r=await fetch(path,{headers:{'Content-Type':'application/json'},...opts});const d=await r.json().catch(()=>({}));if(r.status===401){location.href='login.html'}return{ok:r.ok,status:r.status,data:d}}
function esc(s){return String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
async function logout(){await api('/api/auth/logout',{method:'POST'});location.href='index.html'}
