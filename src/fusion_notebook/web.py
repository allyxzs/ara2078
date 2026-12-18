
import json
I18N={
 "en":{"title":"Fusion Energy Futures Notebook","sub":"Milestones, materials and grid scenarios around the tokamak ring.","temp":"Plasma temperature (million K)","conf":"Confinement time (s)","dens":"Density (10^20/m³)","heat":"Heating power (MW)","mat":"Wall material","demand":"Grid demand (GW)","plant":"Plant size (MW)","run":"Evaluate scenario","result":"Notebook entry","q":"Toy Q","net":"Net electric (MW)","lawson":"Lawson ratio","plants":"Plants for demand","limits":"Honest limits","note":"Toy model. Net-electric fusion is not yet grid reality; dates are scenarios."},
 "pt":{"title":"Caderno de Futuros da Energia de Fusão","sub":"Marcos, materiais e cenários de rede ao redor do anel do tokamak.","temp":"Temperatura do plasma (milhões de K)","conf":"Tempo de confinamento (s)","dens":"Densidade (10^20/m³)","heat":"Potência de aquecimento (MW)","mat":"Material da parede","demand":"Demanda da rede (GW)","plant":"Tamanho da usina (MW)","run":"Avaliar cenário","result":"Anotação do caderno","q":"Q (modelo simples)","net":"Elétrica líquida (MW)","lawson":"Razão de Lawson","plants":"Usinas para a demanda","limits":"Limites honestos","note":"Modelo simples. Fusão com eletricidade líquida ainda não é realidade na rede; datas são cenários."},
 "es":{"title":"Cuaderno de Futuros de la Energía de Fusión","sub":"Hitos, materiales y escenarios de red alrededor del anillo del tokamak.","temp":"Temperatura del plasma (millones de K)","conf":"Tiempo de confinamiento (s)","dens":"Densidad (10^20/m³)","heat":"Potencia de calentamiento (MW)","mat":"Material de la pared","demand":"Demanda de la red (GW)","plant":"Tamaño de la planta (MW)","run":"Evaluar escenario","result":"Nota del cuaderno","q":"Q (modelo simple)","net":"Eléctrica neta (MW)","lawson":"Razón de Lawson","plants":"Plantas para la demanda","limits":"Límites honestos","note":"Modelo simple. La fusión con electricidad neta aún no es realidad en la red; las fechas son escenarios."}}
def pagina():
    return """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ARA 2078</title><style>
*{box-sizing:border-box}body{margin:0;font-family:Georgia,serif;background:#120a12;color:#fdf2f8}
.wrap{max-width:1150px;margin:auto;padding:24px}header{display:flex;flex-wrap:wrap;gap:14px;justify-content:space-between}
h1{font-size:clamp(28px,5vw,50px);color:#f472b6;margin:6px 0}.sub{color:#fbcfe8;font-family:system-ui}
.pills{display:flex;gap:8px;height:fit-content}.pills button{background:#2a1220;color:#f9a8d4;border:1px solid #f472b666;border-radius:999px;padding:8px 16px;cursor:pointer}
.pills button.on{background:#f472b6;color:#111;font-weight:700}
.hero{display:grid;place-items:center;padding:8px}.ring{width:min(420px,88vw);animation:spin 26s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:18px}
.card{background:repeating-linear-gradient(#1e1020 0 30px,#241426 30px 31px);border:1px solid #f472b633;border-radius:18px;padding:22px;font-family:system-ui}
label{display:block;margin:11px 0 5px;color:#fbcfe8}input,select{width:100%;padding:11px;border-radius:10px;border:1px solid #831843;background:#170a14;color:#fff}
button.run{margin-top:16px;width:100%;padding:14px;border:0;border-radius:999px;background:linear-gradient(90deg,#db2777,#f472b6);color:#fff;font-weight:800;cursor:pointer}
.big{font-size:46px;font-weight:800;color:#f472b6}li{margin:6px 0}.note{color:#d8b4c8}
</style></head><body><div class="wrap"><header><div><div>ARA 2078 · 127.0.0.1:20780</div><h1 data-i="title"></h1><p class="sub" data-i="sub"></p></div>
<nav class="pills" id="langs"><button data-l="en">EN</button><button data-l="pt">PT</button><button data-l="es">ES</button></nav></header>
<div class="hero"><svg class="ring" viewBox="0 0 300 300"><circle cx="150" cy="150" r="128" fill="none" stroke="#f472b6" stroke-width="14" stroke-dasharray="42 18" opacity=".9"/><circle cx="150" cy="150" r="94" fill="none" stroke="#db2777" stroke-width="10" stroke-dasharray="20 14"/><circle cx="150" cy="150" r="58" fill="none" stroke="#f9a8d4" stroke-width="7"/><circle cx="150" cy="150" r="24" fill="#f472b6"/></svg></div>
<div class="grid"><section class="card">
<label data-i="temp"></label><input id="tempMK" type="number" value="150">
<label data-i="conf"></label><input id="confinementS" type="number" step="0.1" value="3">
<label data-i="dens"></label><input id="density20" type="number" step="0.1" value="1">
<label data-i="heat"></label><input id="heatingMW" type="number" value="50">
<label data-i="mat"></label><select id="material"><option>tungsten</option><option>steel</option><option>silicon-carbide</option><option>liquid-lithium</option></select>
<label data-i="demand"></label><input id="gridDemandGW" type="number" value="10">
<label data-i="plant"></label><input id="plantMW" type="number" value="500">
<button class="run" id="run" data-i="run"></button><p class="note" data-i="note"></p></section>
<section class="card"><h2 data-i="result"></h2><div class="big" id="q">—</div><div data-i="q"></div><ul id="out"></ul>
<h3 data-i="limits"></h3><ul id="lim"></ul></section></div></div>
<script>
const I18N=__I18N__;let lang=localStorage.getItem("ara2078-lang")||"en";if(!I18N[lang])lang="en";
const $=id=>document.getElementById(id);
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;document.querySelectorAll("[data-i]").forEach(e=>e.textContent=I18N[lang][e.dataset.i]);
document.querySelectorAll("#langs button").forEach(b=>b.classList.toggle("on",b.dataset.l===lang))}
document.querySelectorAll("#langs button").forEach(b=>b.onclick=()=>{lang=b.dataset.l;localStorage.setItem("ara2078-lang",lang);apply()});
async function run(){const body={material:$("material").value};["tempMK","confinementS","density20","heatingMW","gridDemandGW","plantMW"].forEach(k=>body[k]=Number($(k).value));
const r=await (await fetch("/api/evaluate",{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify(body)})).json();
$("q").textContent=r.toyQ??"—";
$("out").innerHTML=[[I18N[lang].lawson,r.lawsonRatio],[I18N[lang].net,r.netElectricMW],[I18N[lang].plants,r.plantsForGridDemand??"—"]].map(x=>"<li><b>"+x[0]+":</b> "+x[1]+"</li>").join("");
$("lim").innerHTML=(r.honestLimits||[r.error]).map(x=>"<li>"+x+"</li>").join("")}
$("run").onclick=run;apply();run();
</script></body></html>""".replace("__I18N__",json.dumps(I18N,ensure_ascii=False))
