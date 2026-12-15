const style=document.createElement('style')
style.textContent=`
main{padding-top:18px}.hero{padding:0}.hero h1{font-size:clamp(23px,3vw,35px);margin:12px 0}.hero p{display:none}
.graphs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,390px),1fr));gap:16px;margin:18px 0}
.graphs .panel{padding:18px;border-radius:16px;overflow:hidden}.graphs h2{font-size:19px;margin-bottom:6px}
.graphs svg{display:block;width:100%;height:auto;overflow:visible}.graphs text{fill:#475872;font:13px Arial}
.graphs [tabindex]:is(:focus,:hover){stroke:#e36509;stroke-width:4;outline:none;cursor:pointer}
.graphs output{display:block;font-size:14px;min-height:36px;color:#17485a;font-weight:bold;padding:9px 0}
.barRow{display:grid;grid-template-columns:minmax(86px,35%) 1fr 54px;align-items:center;font-size:13px;gap:9px;margin:10px 0}
.barRow i{background:#eaf1f6;border-radius:4px}.barRow b{height:11px;display:block;border-radius:4px;background:#087e80}.barRow strong{text-align:right}
.graphs select{font-size:14px;padding:6px}.graphs small{color:#536378;display:block;line-height:1.5}
.graphs .switch{display:flex;align-items:center;justify-content:space-between;gap:6px;flex-wrap:wrap}
@media(max-width:600px){.graphs text{font-size:16px}.graphs .panel{padding:12px}}
`
document.head.append(style)
let metric='matches',teamMetric='played',selectedPlayer=''
function bars(rows,key,label='name'){
 const max=Math.max(1,...rows.map(r=>r[key]||0))
 return rows.map(r=>`<div class="barRow"><span>${esc(r[label])}</span><i><b style="width:${100*(r[key]||0)/max}%"></b></i><strong>${fmt(r[key])}</strong></div>`).join('')
}
function picker(id,keys,value){
 return '<select aria-label="'+id+'" id="'+id+'">'+Object.entries(keys).map(([k,v])=>'<option value="'+esc(k)+'" '+(k===value?'selected':'')+'>'+esc(v)+'</option>').join('')+'</select>'
}
function plot(data,scatter=false){
 const rows=data.filter(r=>Number.isFinite(r.y)&&Number.isFinite(r.x))
 if(!rows.length)return '<p>No recorded values</p>'
 const max=Math.max(1,...rows.map(r=>r.y)),top=Math.ceil(max/4)*4,right=Math.max(1,...rows.map(r=>r.x))
 const points=rows.map((r,i)=>({...r,u:58+398*(scatter?r.x/right:i/Math.max(1,rows.length-1)),v:210-180*r.y/top}))
 let path=points.map(r=>r.u+','+r.v).join(' ')
 let svg='<svg viewBox="0 0 486 248" role="group" aria-label="Interactive chart">'
 for(let j=0;j<=4;j++){
 const y=210-45*j
 svg+=`<path d="M58 ${y}H456" stroke="#dbe5ee"/><text x="49" y="${y+4}" text-anchor="end">${fmt(top*j/4)}</text>`
 if(scatter)svg+=`<text x="${58+j*99.5}" y="235" text-anchor="middle">${fmt(right*j/4)}</text>`
 }
 if(!scatter)svg+=`<polygon points="58,210 ${path} ${points.at(-1).u},210" fill="#e1f4f2"/><polyline points="${path}" fill="none" stroke="#087e80" stroke-width="3"/>`
 points.forEach((r,i)=>{
 if(!scatter&&(i===points.length-1||(i%Math.ceil(points.length/6)===0&&i<points.length-1-(points.length>8?1:0))))svg+=`<text x="${r.u}" y="235" text-anchor="middle">${esc(r.label)}</text>`
 svg+=`<circle tabindex="0" data-tip="${esc(r.tip)}" aria-label="${esc(r.tip)}" cx="${r.u}" cy="${r.v}" r="${scatter?5+7*r.weight:6}" stroke="white" stroke-width="1.5" fill="${r.highlight?'#cf5500':scatter?'#405ac2':'#087e80'}" fill-opacity=".85"><title>${esc(r.tip)}</title></circle>`
 })
 return svg+'</svg><output>'+esc((points.find(r=>r.highlight)||points.at(-1)).tip)+'</output>'
}
function graphs(d,rows,q){
 const years=Object.entries(IPL),year=$('season').value
 const keys={matches:'Matches',runs:'Batter runs',wickets:'Bowler wickets',players:'Players'}
 const trend=()=>panel('IPL by season','<div class="switch"><small>2008 – 2025 · Explore each point</small>'+picker('Metric',keys,metric)+'</div>'+plot(years.map(([label,v],x)=>({x,label,y:v[metric],tip:label+' · '+fmt(v[metric])+' '+keys[metric].toLowerCase(),highlight:!$('season').hidden&&label===year}))))
 let out=''
 if(page==='Home'&&!q)out=trend()+panel(year+' · Leading batters','<small>Top 10 by runs</small>'+bars(d.bat.slice(0,10),'runs'))
 else if(page==='Insights')out=trend()+panel('Matches by season',bars(rows,'matches','season'))
 else if(page==='Analytics')out=panel('Monthly scoring','<small>Average total runs per match</small>'+plot(d.trend.map((r,x)=>({x,label:r.month.slice(-2),y:r.runs,tip:r.month+' · '+fmt(r.runs)+' runs per match'}))))+panel('Scoring by phase','<small>Runs per over</small>'+bars(d.phases,'rpo','phase'))
 else if(!rows.length)return ''
 else if(page==='Players'||page==='Home'){
 const bat=mode==='bat',key=bat?'runs':'wickets',unit=bat?'strike rate':'average',field=bat?'sr':'avg'
 const top=rows.slice(0,30)
 out=panel('Leading '+(bat?'batters':'bowlers'),'<small>Top 10 · '+key+'</small>'+bars(top.slice(0,10),key))+panel(bat?'Runs vs batting average':'Wickets vs economy','<small>Horizontal · '+key+' &nbsp; Vertical · '+(bat?'average':'economy')+'<br>Bubble size · '+unit+' · Up to 30 leaders with valid figures</small>'+plot(top.map(r=>({x:r[key],y:bat?r.avg:r.economy,weight:(r[field]||0)/Math.max(1,...top.map(t=>t[field]||0)),tip:r.name+' · '+r[key]+' '+key+' · Avg '+fmt(r.avg)+(bat?' · SR '+fmt(r.sr):' · Econ '+fmt(r.economy))})),true))
 const names=rows.map(r=>r.name)
 if(!names.includes(selectedPlayer))selectedPlayer=names[0]
 out+=panel('Player profile',picker('Player',Object.fromEntries(names.map(n=>[n,n])),selectedPlayer)+'<small>Season '+key+' · Seasons played only</small>'+plot(years.map(([label,v],x)=>{let y=v[mode].find(t=>t.name===selectedPlayer)?.[key];return {label,x,y,highlight:label===year,tip:label+' · '+y+' '+key}})))
 }else if(page==='Teams')out=panel('Franchise comparison',picker('TeamMetric',{played:'Matches played',wins:'Wins','win %':'Win percentage',runs:'Runs'},teamMetric)+bars([...rows].sort((a,b)=>b[teamMetric]-a[teamMetric]),teamMetric,'team'))
 else if(page==='Compare')out=['runs','avg','sr','fifties'].map((k,i)=>panel(['Runs','Batting average','Strike rate','Fifties'][i],bars(rows,k))).join('')
 else if(page==='Records')out=['Most runs','Most wickets'].map(k=>panel(k+' · Season leaders',bars(rows.filter(r=>r.record===k).sort((a,b)=>b.total-a.total).slice(0,10).map(r=>({...r,name:r.season+' · '+r.player})),'total'))).join('')
 else if(page==='Matches')out=panel('Recent match totals','<small>Combined regulation runs · Up to 12 latest results</small>'+plot(rows.slice(0,12).reverse().map((r,x)=>({x,label:r.date.slice(5),y:[r.score1,r.score2].reduce((s,v)=>s+(parseInt(v)||0),0),tip:r.date+' · '+r.team1+' '+r.score1+' · '+r.team2+' '+r.score2}))))
 return out?'<div class="graphs">'+out+'</div>':''
}
function bindCharts(){
 for(const el of document.querySelectorAll('[data-tip]'))el.onpointerenter=el.onfocus=el.onclick=()=>el.closest('section').querySelector('output').textContent=el.dataset.tip
 for(const id of ['Metric','TeamMetric','Player'])if($(id))$(id).onchange=e=>{if(id==='Metric')metric=e.target.value;else if(id==='TeamMetric')teamMetric=e.target.value;else selectedPlayer=e.target.value;render();$(id)?.focus({preventScroll:true})}
}
const $=x=>document.getElementById(x), esc=x=>String(x??'—').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])), fmt=x=>typeof x==='number'?x.toLocaleString('en-IN',{maximumFractionDigits:2}):esc(x);let page='Home',mode='bat',a='',b='',exportRows=[];const pages=['Home','Players','Teams','Matches','Analytics','Compare','Records','Insights','Data Quality'];$('season').innerHTML=Object.keys(IPL).reverse().map(y=>`<option>${y}</option>`).join('');function go(p){page=p;$('search').value='';render()}function panel(t,h,c=''){return `<section class="panel ${c}"><h2>${t}</h2>${h}</section>`}function table(rows,cols){exportRows=rows;if(!rows.length)return '<p role="status">No results. Try another name or season.</p>';return `<table><thead><tr>${cols.map(k=>`<th>${esc(k)}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${cols.map(k=>`<td>${fmt(r[k])}</td>`).join('')}</tr>`).join('')}</tbody></table>`}function chart(rows,key){let max=Math.max(1,...rows.map(r=>r[key]||0));return rows.map(r=>`<div style="margin:12px 0">${esc(r.month||r.phase||r.team)} <strong>${fmt(r[key])}</strong><div style="height:9px;background:#edf2fa;border-radius:5px"><div style="height:9px;background:#0875ee;width:${100*(r[key]||0)/max}%;border-radius:5px"></div></div></div>`).join('')}function render(){let d=IPL[$('season').value],q=$('search').value.toLowerCase(),filter=rs=>rs.filter(r=>JSON.stringify(r).toLowerCase().includes(q));$('nav').innerHTML=pages.map(p=>`<button class="${p===page?'active':''}" data-page="${p}">${p}</button>`).join('');let h='',p=d.bat[0],g=d.games.at(-1);exportRows=[];if(page==='Home'&&!q){h=`<div class="kpis">${[['Total batter runs',d.runs],['Bowler wickets',d.wickets],['Matches',d.matches],['Players',d.players]].map(([k,v])=>`<div class="kpi">${k}<strong>${fmt(v)}</strong></div>`).join('')}</div><div class="grid">${panel('Latest recorded match',`<p>${esc(g.date)}</p><div class="score">${g.scores.map(s=>`<div>${esc(s.team)}<strong>${s.runs}/${s.outs}</strong>${Math.floor(s.balls/6)}.${s.balls%6} overs</div>`).join('')}</div><p>${g.winner?esc(g.winner)+' won':'No winner recorded'}</p>`,'match')}${panel('Player Spotlight',`<h1>${esc(p.name)}</h1><p>Runs ${fmt(p.runs)} · Average ${fmt(p.avg)} · SR ${fmt(p.sr)}</p><button data-page="Players">View players</button>`,'spot')}${panel('Season Insights',chart(d.trend,'runs')+'<p class="muted">Average total runs per recorded match, by month</p>')}${panel('Quick Analysis','<div class="quick">'+['Compare','Teams','Analytics','Records'].map(x=>`<button data-page="${x}">${x} →</button>`).join('')+'</div>')}</div>`}else if(page==='Players'||(page==='Home'&&q)){h=panel('Player performance',`<button id="bat">Batting</button> <button id="bowl">Bowling</button>`+table(filter(d[mode]),mode==='bat'?['rank','name','runs','avg','sr','hundreds','fifties']:['rank','name','wickets','economy','avg']))}else if(page==='Records'){
const records=Object.entries(IPL).flatMap(([season,x])=>[
{season,record:'Most runs',player:x.bat[0].name,total:x.bat[0].runs},
{season,record:'Most wickets',player:x.bowl[0].name,total:x.bowl[0].wickets}
]).reverse();
h=panel('Season leaders · 2008–2025',table(filter(records),['season','record','player','total']))
}else if(page==='Teams'){h=panel('Team performance',table(filter(d.teams.map(t=>{
const games=d.games.filter(g=>[g.team1,g.team2].includes(t.team));
const wins=games.filter(g=>g.winner===t.team).length;
return {...t,played:games.length,wins,'win %':games.length?100*wins/games.length:null}
}).sort((x,y)=>y.wins-x.wins)),['team','played','wins','win %','runs']))}else if(page==='Matches'){h=panel('Match results',table(filter(d.games.slice().reverse().map(g=>{
const score=name=>{const r=g.scores.find(x=>x.team===name);return r?r.runs+'/'+r.outs:'—'};
return {date:g.date,team1:g.team1,score1:score(g.team1),team2:g.team2,score2:score(g.team2),winner:g.winner||'No winner recorded'}
})),['date','team1','score1','team2','score2','winner']))}else if(page==='Analytics'){h=`<div class="grid">${panel('Monthly runs per match',chart(d.trend,'runs'))}${panel('Monthly wickets per match',chart(d.trend,'wickets'))}${panel('Match phase run rate',chart(d.phases,'rpo'))}${panel('Season leaders',`<p>Top batter: ${esc(p.name)} — ${p.runs} runs</p><p>Top bowler: ${esc(d.bowl[0].name)} — ${d.bowl[0].wickets} wickets</p>`)}</div>`}else if(page==='Insights'){
const rows=Object.entries(IPL).map(([season,x])=>({season,matches:x.matches,'batter runs':x.runs,'bowler wickets':x.wickets,players:x.players}));
h=panel('Season comparison',table(rows,['season','matches','batter runs','bowler wickets','players']))
}else if(page==='Compare'){let names=d.bat.map(p=>p.name);if(!names.includes(a))a=names[0];if(!names.includes(b))b=names[1];let opts=v=>names.map(n=>`<option ${n===v?'selected':''}>${esc(n)}</option>`).join('');h=panel('Compare players',`<select id="a" aria-label="First player">${opts(a)}</select> <select id="b" aria-label="Second player">${opts(b)}</select>`+table(d.bat.filter(p=>p.name===a||p.name===b),['name','runs','avg','sr','hundreds','fifties']))}else{h=panel('Data quality',Object.entries(QUALITY).map(([k,v])=>`<p>${esc(k)}: ${fmt(v)}</p>`).join(''))}$('search').hidden=!['Home','Players','Teams','Matches','Records'].includes(page);
$('season').hidden=['Records','Insights','Data Quality'].includes(page);
if(!exportRows.length&&page==='Home'&&!q)exportRows=[{season:$('season').value,matches:d.matches,players:d.players,runs:d.runs,wickets:d.wickets}];
if(page==='Analytics')exportRows=d.trend;
if(page==='Data Quality')exportRows=[QUALITY];
$('export').disabled=!exportRows.length;
const visuals=graphs(d,exportRows,q);
if(page==='Analytics')h=panel('Monthly wickets per match',chart(d.trend,'wickets'));
if(visuals&&h.includes('<table>')&&['Compare','Players','Home'].includes(page))h=h.replace('<table>',visuals+'<table>');
else h=visuals+h;
$('content').innerHTML=h;bindCharts();document.querySelectorAll('[data-page]').forEach(el=>el.onclick=()=>go(el.dataset.page));for(let k of ['bat','bowl'])if($(k))$(k).onclick=()=>{mode=k;render()};if($('a')){$('a').onchange=e=>{a=e.target.value;render()};$('b').onchange=e=>{b=e.target.value;render()}}} $('season').onchange=render;$('search').oninput=render;$('export').onclick=()=>{if(!exportRows.length){alert('Open a statistics table to export.');return}let keys=Object.keys(exportRows[0]),csv=[keys.join(','),...exportRows.map(r=>keys.map(k=>'"'+String(r[k]??'').replaceAll('"','""')+'"').join(','))].join('\n');let url=URL.createObjectURL(new Blob([csv],{type:'text/csv'})),link=document.createElement('a');link.href=url;link.download='Crickiii-'+page+'.csv';link.click();URL.revokeObjectURL(url)};render();
