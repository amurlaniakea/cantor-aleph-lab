// SPDX-FileCopyrightText: 2026 Pedro Sordo Martínez <amurlaniakea@gmail.com>
// SPDX-License-Identifier: AGPL-3.0-or-later
const test=require('node:test'),assert=require('node:assert'),fs=require('node:fs'),vm=require('node:vm');
const h=fs.readFileSync('index.html','utf8');
test('licencia, autoría y firma',()=>{for(const s of ['SPDX-License-Identifier: AGPL-3.0-or-later','Pedro Sordo Martínez','rel="noopener me"','github.com/amurlaniakea/cantor-aleph-lab'])assert.ok(h.includes(s),s)});
test('todas las vistas se dibujan en ES/FR/EN',()=>{
  const el=new Proxy({dataset:{},style:{},value:'1',getContext:()=>({clearRect(){},fillRect(){}}),insertAdjacentHTML(){},remove(){}},{get:(o,k)=>o[k]});
  const c={document:{querySelector:()=>el,querySelectorAll:()=>[],documentElement:{dataset:{theme:'dark'}},body:{}},getComputedStyle:()=>({}),setTimeout(){}};
  vm.createContext(c);
  vm.runInContext(h.split('<script>')[1].split('</script>')[0]+';for(L=0;L<3;L++)for(tab=0;tab<views.length;tab++)show();globalThis.out={T,X,B,n:views.length}',c);
  assert.strictEqual(c.out.n,5);
  for(const r of [...Object.values(c.out.T),...c.out.X.flat(),...c.out.B])assert.ok(r.length===3&&r.every(Boolean));
});
