let workflows=[];
(async()=>{const cfg=await api('/api/config');const url=cfg.data.langflow_url;
document.getElementById('lfFrame').src=url;document.getElementById('lfOpen').href=url;document.getElementById('lfUrl').textContent=url;
const h=await api('/api/langflow/health');document.getElementById('health').innerHTML=h.data.reachable?'<div class="ok">Langflow reachable at '+esc(url)+'</div>':'<div class="err">Langflow not reachable at '+esc(url)+'. Start it with <b>langflow run</b> in a separate terminal, then refresh. The editor frame below will stay blank until Langflow is running and embedding is allowed.</div>';
const r=await api('/api/workflows');workflows=r.data.workflows;
document.getElementById('practicals').innerHTML=workflows.map((w,i)=>'<div class="card"><h3>'+esc(w.title)+'</h3><p>'+esc(w.description)+'</p><p><b>Expected structure:</b> '+esc(w.structure)+'</p><p>'+esc(w.instructions)+'</p><button class="btn ghost" onclick="pick('+i+')">Use this practical</button></div>').join('');
document.getElementById('runs').innerHTML=r.data.runs.length?r.data.runs.map(x=>'<p>'+esc(x.status)+' · '+esc(x.input)+' → '+esc(String(x.output).slice(0,160))+'</p>').join(''):'<p class="muted">No executions yet.</p>';
})();
function pick(i){document.getElementById('currentPractical').textContent=workflows[i].title;document.getElementById('workflowId').value=workflows[i].id;if(workflows[i].langflow_flow_id)document.getElementById('flowId').value=workflows[i].langflow_flow_id}
async function executeFlow(){const body={workflow_id:document.getElementById('workflowId').value||null,flow_id:document.getElementById('flowId').value,message:document.getElementById('message').value};
document.getElementById('output').textContent='Executing via Flask → Langflow…';
const r=await api('/api/workflows/execute',{method:'POST',body:JSON.stringify(body)});
document.getElementById('output').textContent=(r.data.ok?'SUCCESS\n':'ERROR\n')+(r.data.output||r.data.error||'Unknown error')}
async function submitPractical(){const wid=document.getElementById('workflowId').value;const ev=document.getElementById('output').textContent;
const a=await api('/api/assignments');const match=a.data.assignments.find(x=>String(x.workflow_id)===String(wid))||a.data.assignments[0];
const r=await api('/api/assignments/'+match.id+'/submit',{method:'POST',body:JSON.stringify({evidence:ev})});
alert(r.ok?'Practical submitted.':'Submission failed: '+(r.data.error||''))}