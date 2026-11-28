'use strict';
const link=document.getElementById('tally-link'),status=document.getElementById('tally-status');
const raw=window.KAD_CONFIG?.tallyUrl;
if(link && typeof raw==='string' && /^https:\/\/tally\.so\/r\/[A-Za-z0-9]+\/?$/.test(raw)){link.href=raw;link.hidden=false;if(status)status.hidden=true;}
const list=document.getElementById('signer-list');
if(list){
 const safe=x=>typeof x==='string'?x.trim():'';
 const rows=(Array.isArray(window.KAD_SIGNATORIES)?window.KAD_SIGNATORIES:[]).filter(x=>x&&safe(x.name));
 const count=document.getElementById('signer-count'),none=document.getElementById('no-signers'),noResults=document.getElementById('no-results'),search=document.getElementById('signer-search');
 const limit=Number(list.dataset.limit)||0;
 if(count)count.textContent=String(rows.length);if(none)none.hidden=rows.length!==0;
 function draw(){const q=safe(search?.value).toLocaleLowerCase();const matched=rows.filter(r=>[r.name,r.affiliation,r.country].map(safe).join(' ').toLocaleLowerCase().includes(q));list.replaceChildren();for(const r of (limit?matched.slice(0,limit):matched)){const li=document.createElement('li');li.className='signer';for(const [tag,cls,value] of [['strong','',r.name],['span','affiliation',r.affiliation],['span','country',r.country]]){if(!safe(value))continue;const el=document.createElement(tag);el.className=cls;el.textContent=safe(value);li.append(el);}list.append(li);}if(noResults)noResults.hidden=!(rows.length&&matched.length===0);}
 draw();search?.addEventListener('input',draw);
}
