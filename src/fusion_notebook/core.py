
import math
MATERIALS={"tungsten":{"heat":0.9,"neutron":0.55,"note":"High melting point; brittle, activation concerns."},
 "steel":{"heat":0.55,"neutron":0.6,"note":"Reduced-activation steels are a leading structural option."},
 "silicon-carbide":{"heat":0.75,"neutron":0.8,"note":"Composites promise low activation; joining is hard."},
 "liquid-lithium":{"heat":0.7,"neutron":0.65,"note":"Self-healing wall concepts; corrosion and safety work remains."}}
MILESTONES=[("First plasma / integrated commissioning",0.15),("Burning plasma (Q~1)",0.35),
 ("Net electric pilot",0.6),("Commercial plant on grid",0.85),("Fleet scale-up",1.0)]
def evaluate(c):
    for k in ("tempMK","confinementS","density20","heatingMW","gridDemandGW","plantMW"):
        if not (isinstance(c.get(k),(int,float)) and c[k]>0): raise ValueError(k+" must be > 0")
    if c.get("material") not in MATERIALS: raise ValueError("material must be one of: "+", ".join(MATERIALS))
    # Lawson triple product: n(10^20 m^-3) * T(keV) * tau(s); 150 MK ~ 12.9 keV. Ignition ~ 3e21 keV s m^-3 => 30 in these units.
    t_kev=c["tempMK"]/11.6
    triple=c["density20"]*t_kev*c["confinementS"]
    lawson_ratio=triple/30.0
    # Toy Q: saturating function of Lawson ratio.
    q=10*lawson_ratio/(1+lawson_ratio)
    fusion_mw=round(q*c["heatingMW"],1)
    net_mw=round(0.4*fusion_mw-c["heatingMW"],1)  # 40% thermal-electric toy efficiency
    m=MATERIALS[c["material"]]
    material_score=round(100*(0.5*m["heat"]+0.5*m["neutron"]),1)
    plants_needed=math.ceil(c["gridDemandGW"]*1000/c["plantMW"]) if net_mw>0 else None
    progress=min(1.0,0.65*min(1,lawson_ratio)+0.35*(material_score/100))
    reached=[name for name,thr in MILESTONES if progress>=thr]
    return {"tempKeV":round(t_kev,2),"tripleProduct":round(triple,2),"lawsonRatio":round(lawson_ratio,3),
      "toyQ":round(q,2),"fusionPowerMW":fusion_mw,"netElectricMW":net_mw,
      "material":c["material"],"materialScore":material_score,"materialNote":m["note"],
      "plantsForGridDemand":plants_needed,"milestonesReachedToy":reached,
      "honestLimits":["Toy Lawson/Q model; real reactors need full plasma, magnet, blanket and tritium-breeding engineering.",
       "Net-electric fusion is not yet demonstrated at grid scale; dates are scenarios, not promises.",
       "Neutron damage, tritium supply and remote maintenance may dominate cost and availability.",
       "This notebook does not design a reactor and is not energy-policy advice."]}
DEMO={"tempMK":150,"confinementS":3.0,"density20":1.0,"heatingMW":50,"material":"tungsten","gridDemandGW":10,"plantMW":500}
def demo(): return {"agent":"ara2078","referenceDate":"2026-12-18","input":DEMO,"result":evaluate(DEMO)}
def grafico_svg():
    rows=[]
    for i,(k,v) in enumerate(MATERIALS.items()):
        score=(v["heat"]+v["neutron"])/2; w=int(score*500)
        rows.append(f'<text x="30" y="{70+i*52}" fill="#e5e7eb" font-family="sans-serif" font-size="17">{k}</text><rect x="250" y="{52+i*52}" width="{w}" height="26" rx="8" fill="#f472b6" opacity="{0.45+score*0.55:.2f}"/><text x="{265+w}" y="{70+i*52}" fill="#f472b6" font-family="sans-serif" font-size="16">{score:.2f}</text>')
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 320"><rect width="900" height="320" fill="#0a0c14"/><text x="30" y="36" fill="#f472b6" font-family="sans-serif" font-size="22" font-weight="bold">Wall-material toy scores (heat + neutron tolerance)</text>\n'+"\n".join(rows)+"\n</svg>\n"
