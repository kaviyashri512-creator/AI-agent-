async function authSubmit(e,mode){e.preventDefault();const f=e.target;const body=Object.fromEntries(new FormData(f));
const r=await api('/api/auth/'+mode,{method:'POST',body:JSON.stringify(body)});
if(r.ok)location.href=r.data.user.role==='admin'?'admin.html':'dashboard.html';
else document.getElementById('msg').innerHTML='<div class="err">'+esc(r.data.error||'Failed')+'</div>'}
