const charts = {};
const money = value => new Intl.NumberFormat('en-US',{style:'currency',currency:'USD',maximumFractionDigits:0}).format(Number(value||0));
function draw(id,type,labels,datasets,options={}) {
  if(charts[id]) charts[id].destroy();
  const ctx=document.getElementById(id);
  charts[id]=new Chart(ctx,{type,data:{labels,datasets},options:{responsive:true,maintainAspectRatio:false,
    plugins:{legend:{display:type==='doughnut',position:'bottom',labels:{boxWidth:8,font:{size:10}}}},
    scales:type==='doughnut'?{}:{x:{grid:{display:false},ticks:{font:{size:9},color:'#929caf'}},y:{grid:{color:'#f0f2f6'},ticks:{font:{size:9},color:'#929caf'}}},
    ...options}});
}
async function loadDashboard(){
  const error=document.getElementById('error'); error.classList.add('hidden');
  try{
    const response=await fetch('/api/dashboard');
    const data=await response.json();
    if(!response.ok) throw new Error(data.error||'Unable to load dashboard data');
    const k=data.kpis;
    document.getElementById('mrr').textContent=money(k.mrr);
    document.getElementById('arr').textContent=money(k.arr);
    document.getElementById('customers').textContent=Number(k.customers).toLocaleString();
    document.getElementById('active').textContent=Number(k.active).toLocaleString();
    document.getElementById('churn').textContent=k.churn_rate+'%';
    document.getElementById('churned').textContent=Number(k.churned).toLocaleString();
    draw('revenueChart','line',data.monthly_revenue.map(x=>x.month),[{label:'Collected revenue',data:data.monthly_revenue.map(x=>Number(x.revenue)),borderColor:'#6b5ce7',backgroundColor:'#6b5ce71b',fill:true,tension:.35,pointRadius:2}]);
    draw('planChart','doughnut',data.revenue_by_plan.map(x=>x.plan),[{data:data.revenue_by_plan.map(x=>Number(x.mrr)),backgroundColor:['#695be8','#27b6a5','#f2b45c','#7f91ad'],borderWidth:0}]);
    draw('churnChart','bar',data.churn_by_plan.map(x=>x.plan),[{label:'Churn rate %',data:data.churn_by_plan.map(x=>Number(x.churn_rate)),backgroundColor:'#f08c83',borderRadius:5}]);
    draw('monthlyChurnChart','line',data.monthly_churn.map(x=>x.month),[{label:'Churned',data:data.monthly_churn.map(x=>Number(x.churned)),borderColor:'#e79b55',tension:.3,pointRadius:2}]);
    draw('segmentChart','doughnut',data.segments.map(x=>x.segment),[{data:data.segments.map(x=>Number(x.customers)),backgroundColor:['#695be8','#27b6a5','#f2b45c','#8b9ab4'],borderWidth:0}]);
    document.getElementById('topCustomers').innerHTML=data.top_customers.map(x=>`<tr><td>${escapeHtml(x.customer_name)}<br><small>${escapeHtml(x.country||'')}</small></td><td>${escapeHtml(x.customer_segment||'')}</td><td>${money(x.lifetime_revenue)}</td></tr>`).join('');
  }catch(e){error.textContent='Dashboard error: '+e.message;error.classList.remove('hidden')}
}
function escapeHtml(value){return String(value??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
document.getElementById('refreshBtn').addEventListener('click',loadDashboard);
loadDashboard();
