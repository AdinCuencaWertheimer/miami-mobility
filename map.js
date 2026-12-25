const xy=([lon,lat])=>[(lon+80.45)*1240,(26.006-lat)*1380];
const line=paths=>paths.map(path=>'M'+path.map(pt=>xy(pt).map(n=>n.toFixed(1)).join(',')).join('L')).join('');
let layer='<defs><clipPath id="bounds"><rect width="510" height="525"/></clipPath></defs><g clip-path="url(#bounds)" fill="none" stroke="#5e9197">';
data.network.forEach(([id,n,a,b,paths],i)=>{layer+='<path data-road="'+i+'" stroke-width="'+(n>100000?3:n>45000?1.7:.8)+'" d="'+line(paths)+'"/>'});
layer+='</g><path id="focus" pointer-events="none" fill="none" stroke="#ff885f" stroke-width="5"/>';
const sites=data.sis.sort((a,b)=>a.attributes.Rank-b.attributes);
const shifts=[[41,-7],[28,-10],[-40,-26],[26,8],[-42,3],[20,22],[30,-16],[44,20],[-22,20],[-30,-16]];
sites.forEach(({attributes:a,geometry:g},i)=>{
$('rank').add(new Option(a.Rank+' · '+a.Facility,i));
let path=g.paths[0],[x,y]=xy(path[Math.floor(path.length/2)]),[dx,dy]=shifts[i];
layer+='<g role="button" tabindex="0" aria-label="Rank '+a.Rank+'" data-site="'+i+'"><line stroke="#c2ef71" x1="'+x+'" y1="'+y+'" x2="'+(x+dx)+'" y2="'+(y+dy)+'"/><circle cx="'+(x+dx)+'" cy="'+(y+dy)+'" r="13" fill="#cbf66f"/><text x="'+(x+dx)+'" y="'+(y+dy+5)+'" font-size="14" text-anchor="middle" font-weight="bold">'+a.Rank+'</text></g>'
});
$('roadmap').innerHTML=layer+'<text x="450" y="40" fill="white">↑ N</text>';
function site(i){
 $('rank').value=i;let {attributes:a,geometry:g}=sites[i];
 $('focus').setAttribute('d',line(g.paths));
 $('stats').replaceChildren();
 for(let text of [a.Facility,a.Vehicle_Hours_Delay.trim()+' vehicle-hours of delay',a.Avg__Max__Length__miles_+' mi average maximum length','Travel time reliability ratio · '+a.LOTTR]){
 let p=document.createElement('p');p.textContent=text;$('stats').append(p)}
}
$('rank').onchange=()=>site(+$('rank').value);
$('roadmap').querySelectorAll('[data-site]').forEach(g=>{g.onclick=()=>site(+g.dataset.site);g.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();g.onclick()}}});
$('roadmap').querySelectorAll('[data-road]').forEach(g=>g.onclick=()=>{
 let [id,n,a,b,path]=data.network[g.dataset.road];$('rank').selectedIndex=-1;$('focus').setAttribute('d',line(path));
 $('stats').textContent='FDOT '+id+' · '+a+' to '+b+' · '+(n>0?n.toLocaleString()+' vehicles/day':'Count unavailable');
});
site(0);
const vol=data.volume;
$('vol').textContent='We tested '+vol.test.toLocaleString()+' site and roadway pairs. The smallest mean absolute error was '+Math.min(...vol.mae).toLocaleString()+' vehicles per day.';
$('vtable').innerHTML=['Previous year','Ridge regression','Random forest','XGBoost'].map((m,i)=>'<tr><td>'+m+'</td><td>'+vol.mae[i].toLocaleString()+'</td></tr>').join('');
let rainIndex=23;
function weather(){
let z=data[area];
$('raintext').textContent='Across 24 months the correlation between precipitation and congestion was '+z.correlation+' for the selected area.';
$('rainbars').replaceChildren();
data.rain.forEach((r,i)=>{let b=document.createElement('button');b.style.height=Math.max(4,100*r/Math.max(...data.rain))+'%';
b.title=months[i%12]+' '+(2024+Math.floor(i/12))+' · '+r.toFixed(1)+' mm · '+z.monthly[i]+'% congestion';
b.setAttribute('aria-label',b.title);if(i===rainIndex){b.style.background='#d55a36';$('rainread').textContent=b.title}
b.onclick=()=>{rainIndex=i;weather();$('rainbars').children[i].focus({preventScroll:true})};$('rainbars').append(b)})
}
weather();
