(async()=>{const r=await api('/api/progress');const p=r.data.progress,u=r.data.user;
document.getElementById('welcome').textContent='Welcome, '+u.name;
document.getElementById('stats').innerHTML=
[['Course progress',p.percent+'%'],['Lessons completed',p.lessons_completed+' / '+p.lessons_total],['Quiz average',p.quiz_average+'%'],['Assignments submitted',p.submissions],['Workflow runs',p.workflow_runs]]
.map(x=>'<div class="card"><div class="muted">'+x[0]+'</div><h2>'+x[1]+'</h2></div>').join('');
document.getElementById('bar').style.width=p.percent+'%';
document.getElementById('quizzes').innerHTML=p.quizzes.length?p.quizzes.map(q=>'<p>Module '+q.module_id+': <b>'+q.score+'%</b></p>').join(''):'<p class="muted">No quizzes yet.</p>';
const c=await api('/api/courses');document.getElementById('courses').innerHTML=c.data.courses.map(x=>'<div class="card"><h3>'+esc(x.title)+'</h3><p>'+esc(x.description)+'</p><a class="btn" href="courses.html">Continue Learning</a></div>').join('');
})()