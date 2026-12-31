let workflows=[];
(async()=>{const cfg=await api('/api/config');const url=cfg.data.n8n_url;
document.getElementById('n8nFrame').src=url;document.getElementById('n8nOpen').href=url;document.getElementById('n8nUrl').textContent=url;
const h=await api('/api/n8n/health');document.getElementById('health').innerHTML=h.data.reachable?'<div class="ok">n8n reachable at '+esc(url)+'</div>':'<div class="err">n8n not reachable at '+esc(url)+'. Start it with <b>n8n start</b> in a separate terminal (or check N8N_URL), then refresh. The editor frame below will stay blank until n8n is running and embedding is allowed — you can also open n8n directly in a new tab.</div>';
const r=await api('/api/workflows');workflows=r.data.workflows;
document.getElementById('practicals').innerHTML=workflows.map((w,i)=>'<div class="card"><h3>'+esc(w.title)+'</h3><p>'+esc(w.description)+'</p><p><b>Expected structure:</b> '+esc(w.structure)+'</p><p>'+esc(w.instructions)+'</p><button class="btn ghost" onclick="pick('+i+')">Use this practical</button></div>').join('');
document.getElementById('runs').innerHTML=r.data.runs.length?r.data.runs.map(x=>'<p>'+esc(x.status)+' · '+esc(x.input)+' → '+esc(String(x.output).slice(0,160))+'</p>').join(''):'<p class="muted">No executions yet.</p>';
})();
function pick(i){document.getElementById('currentPractical').textContent=workflows[i].title;document.getElementById('workflowId').value=workflows[i].id;if(workflows[i].n8n_webhook_path)document.getElementById('flowId').value=workflows[i].n8n_webhook_path}
async function executeFlow(){const body={workflow_id:document.getElementById('workflowId').value||null,flow_id:document.getElementById('flowId').value,message:document.getElementById('message').value};
document.getElementById('output').textContent='Executing via Flask → n8n…';
const r=await api('/api/workflows/execute',{method:'POST',body:JSON.stringify(body)});
document.getElementById('output').textContent=(r.data.ok?'SUCCESS\n':'ERROR\n')+(r.data.output||r.data.error||'Unknown error')}
async function submitPractical(){const wid=document.getElementById('workflowId').value;const ev=document.getElementById('output').textContent;
const a=await api('/api/assignments');const match=a.data.assignments.find(x=>String(x.workflow_id)===String(wid))||a.data.assignments[0];
const r=await api('/api/assignments/'+match.id+'/submit',{method:'POST',body:JSON.stringify({evidence:ev})});
alert(r.ok?'Practical submitted.':'Submission failed: '+(r.data.error||''))}