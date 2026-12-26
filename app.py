import streamlit as st

st.set_page_config(
    page_title="PSNACET R2022 CSE CGPA Calculator",
    page_icon="🎓",
    layout="wide",
)

# Hide Streamlit's own header and padding so the design fills the screen
st.markdown(
    """
<style>
#MainMenu, footer, header[data-testid="stHeader"] {display: none;}
.block-container {padding: 0; max-width: 100%;}
[data-testid="stVerticalBlock"] {gap: 0;}
[data-testid="stElementContainer"]:has(style) {display: none;}
iframe {display: block; width: 100%; height: 100vh !important; height: 100dvh !important;}
</style>
""",
    unsafe_allow_html=True,
)

PAGE = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PSNA CSE CGPA calculator</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap">
<style>
body{margin:0}
/* Layout: app header, indigo result card, mode tabs, two input cards, scale and formula */
:root{--bg:#f8fafc;--card:#fff;--ink:#0f172a;--mute:#64748b;--line:#e2e8f0;--field:#f8fafc;--chip:#f1f5f9;--sel:#e0e7ff;--acc:#4338ca;--red:#e11d48}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0b1020;--card:#141b2f;--ink:#eef2ff;--mute:#94a3b8;--line:#27314b;--field:#0f1628;--chip:#1f2942;--sel:#312e81;--acc:#a5b4fc;--red:#fb7185;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#0b1020;--card:#141b2f;--ink:#eef2ff;--mute:#94a3b8;--line:#27314b;--field:#0f1628;--chip:#1f2942;--sel:#312e81;--acc:#a5b4fc;--red:#fb7185;color-scheme:dark}
*{box-sizing:border-box}
body{background:var(--bg);color:var(--ink);font:14px/1.5 Inter,system-ui,sans-serif;font-variant-numeric:tabular-nums}
.wrap{max-width:1040px;margin:auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
.top{display:flex;flex-wrap:wrap;align-items:center;gap:12px;padding-block:16px}
.logo{width:56px;height:56px;border-radius:16px;display:grid;place-items:center;background:linear-gradient(135deg,#4f46e5,#2563eb);box-shadow:0 8px 20px -8px #4f46e5}
.name{flex:1;min-width:180px}.name b{display:block;font-size:19px}.name span{color:var(--mute)}
button,input,select{font:600 14px Inter,system-ui,sans-serif;color:var(--ink)}
button{cursor:pointer;border:0;background:none;border-radius:10px;padding:8px 12px}
button:focus-visible,input:focus-visible,select:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.hero{color:#fff;border-radius:28px;padding:clamp(22px,4vw,42px);background:linear-gradient(160deg,#4338ca,#4f46e5 55%,#2563eb);box-shadow:0 20px 40px -20px #4f46e5}
.hr{display:flex;flex-wrap:wrap;justify-content:space-between;gap:16px}
.lbl{font-weight:700;letter-spacing:.03em;opacity:.85}
.pill{display:inline-block;margin-left:10px;padding:4px 14px;border-radius:99px;background:#ffffff33;border:1px solid #ffffff4d;font-size:13px;font-weight:700}
.big{font-size:clamp(64px,13vw,96px);font-weight:800;line-height:1.1;letter-spacing:-.03em}
.big small{font-size:28px;font-weight:700;opacity:.7;letter-spacing:0}
.side{text-align:right;margin-left:auto}.side span{display:block;font-weight:600;opacity:.75}.side b{display:block;font-size:30px;margin-bottom:8px}
.track{height:14px;border-radius:99px;background:#1e1b6b66;margin-top:14px;overflow:hidden}
.track i{display:block;height:100%;width:0;border-radius:99px;background:linear-gradient(90deg,#6ee7b7,#a5f3fc,#fff)}
.tabs{display:flex;flex-wrap:wrap;gap:4px;margin:20px 0;padding:5px;background:var(--card);border:1px solid var(--line);border-radius:16px}
.tabs button{flex:1;color:var(--mute);white-space:nowrap}
.tabs button[aria-pressed="true"]{background:var(--sel);color:var(--ink)}
.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:24px;margin-bottom:24px}
.card{background:var(--card);border:1px solid var(--line);border-radius:28px;padding:24px;min-width:0}
h2{font-size:20px;margin:0}p{margin:2px 0 0;color:var(--mute)}
.fields{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:20px 0}
label{display:grid;gap:5px;font-size:13px;font-weight:700;color:var(--mute);min-width:0}
input,select{width:100%;min-width:0;background:var(--field);border:1px solid var(--line);border-radius:14px;padding:16px;font-size:18px;font-weight:700}
.q{font-weight:700;font-size:13px;color:var(--mute);margin-bottom:10px}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips button{background:var(--chip)}
.chips button[aria-pressed="true"]{background:var(--sel)}
.cap{font-size:13px;font-weight:800;letter-spacing:.05em;color:var(--mute);margin:0 0 12px}
.g{padding:5px 12px;border-radius:10px;font-weight:700;border:1px solid;background:color-mix(in srgb,currentColor 9%,transparent)}
.formula{background:var(--field);border-radius:16px;padding:16px;text-align:center;color:var(--acc);font-family:ui-monospace,monospace}
.row{display:grid;grid-template-columns:minmax(0,1fr) 108px;gap:12px;align-items:center;padding:10px 0;border-top:1px solid var(--line)}
.row small{display:block;color:var(--mute)}.row select{padding:10px;font-size:15px}
.sem{margin-bottom:16px}
.sh{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px;margin-bottom:12px}
footer{height:40px}
</style>
</head>
<body>
<div class="wrap">
<header class="top">
 <div class="logo"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round"><path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11.5V16c3.5 3 8.500 3 12 0v-4.500"/></svg></div>
 <div class="name"><b>PSNACET — B.E. CSE (R2022)</b><span>CGPA &amp; SGPA Calculator • 163 Credits</span></div>
 <button id="share">⤴ Share</button><button id="reset" style="color:var(--red)">↻ Reset</button><button id="theme" aria-label="Switch light or dark theme">☾</button>
</header>
<section class="hero" aria-live="polite">
 <div class="hr"><div><span class="lbl" id="lbl"></span><span class="pill" id="pill"></span><div class="big"><span id="big"></span> <small>/ 10.0</small></div></div>
 <div class="side"><span id="l1"></span><b id="v1"></b><span id="l2"></span><b id="v2"></b></div></div>
 <div class="track"><i id="fill"></i></div>
</section>
<div class="tabs" id="tabs" aria-label="Calculation mode"></div>
<div id="view"></div>
<div class="two">
 <section class="card"><div class="cap">10-POINT GRADE SCALE</div><div class="chips" id="scale"></div></section>
 <section class="card"><div class="cap">FORMULA &amp; NOTE</div><div class="formula">GPA = Σ(Credit × Grade Point) / Σ(Credits)</div><p>Non-credit / Induction / NCC courses are excluded. Includes GE3152 and GE3252.</p></section>
</div>
<footer></footer>
</div>
<script>
const CUR={"Semester I": [["HS2121", "Professional English and Functional Skills", 4], ["MA2122", "Calculus for Engineers", 4], ["PH2123", "Engineering Physics", 3], ["CY2124", "Engineering Chemistry", 3], ["GE2125", "Problem Solving and Python Programming", 3], ["GE3152", "Heritage of Tamils", 1], ["GE2181", "Problem Solving and Python Programming Lab", 2], ["BS2182", "Physics and Chemistry Lab", 2]], "Semester II": [["HS2221", "Communicative English", 2], ["MA2224", "Probability, Statistics and Linear Algebra", 4], ["PH2221", "Quantum Physics", 3], ["GE2221", "Engineering Graphics", 4], ["EE2225", "Basic Electrical and Electronics Engineering", 3], ["CS2221", "Programming in C", 3], ["GE3252", "Tamils and Technology", 1], ["GE2281", "Engineering Practices Lab", 2], ["CS2281", "Programming in C Lab", 1.5], ["HS2281", "Communication and Soft Skills Lab", 1.5]], "Semester III": [["MA2C21", "Discrete Mathematics", 4], ["EC2C22", "Digital Principles and Computer Organization", 4], ["CS2321", "Software Engineering", 3], ["CS2312", "Data Structures", 3], ["CS2323", "Object Oriented Programming", 3], ["CS2381", "Data Structures Using C++ Lab", 1.5], ["CS2382", "OOP Lab", 1.5], ["GE2381", "Professional Development", 1]], "Semester IV": [["CS2411", "Theory of Computation", 3], ["CS2C12", "Database Management Systems", 3], ["CS2413", "Computer Networks", 3], ["CS2414", "Design and Analysis of Algorithm", 3], ["IT2C25", "Introduction to Operating Systems", 3], ["GE2421", "Environmental Sciences and Sustainability", 2], ["CS2481", "DBMS Lab", 1.5], ["CS2482", "Operating Systems Lab", 1.5], ["CS2483", "Networks Lab", 1.5]], "Semester V": [["CS2C11", "Artificial Intelligence and Machine Learning", 3], ["CS2512", "Compiler Design", 4], ["CS2513", "Object Oriented Analysis and Design", 4], ["CS2C14", "Foundations of Data Science", 3], ["PEC1", "Professional Elective I", 3], ["PEC2", "Professional Elective II", 3], ["CS2581", "AI & ML Lab", 1.5], ["CS2582", "Data Science Lab", 1.5]], "Semester VI": [["CS2611", "Cryptography and Cyber Security", 4], ["CS2612", "Internet of Things", 4], ["OEC1", "Open Elective I", 3], ["OEC2", "Open Elective II", 3], ["OEC3", "Open Elective III", 3], ["PEC3", "Professional Elective III", 3], ["PEC4", "Professional Elective IV", 3], ["CS2698", "Mini Project", 1.5]], "Semester VII": [["GE2721", "Human Values and Ethics", 2], ["MGT", "Management Elective", 3], ["PEC5", "Professional Elective V", 3], ["PEC6", "Professional Elective VI", 3], ["OEC4", "Open Elective IV", 3], ["CS2791", "Summer Internship", 2]], "Semester VIII": [["CS2891", "Project Work / Internship", 10]]};
const GP={"Skip":null,"O":10,"A+":9,"A":8,"B+":7,"B":6,"C":5,"U/RA":0};
const SEMS=Object.keys(CUR),CR=SEMS.map(s=>CUR[s].reduce((a,c)=>a+c[2],0));
const fresh=()=>({pc:"",pcr:"",cs:"",ccr:""});
let mode=0,P=fresh(),G={},one=SEMS[0];
const $=id=>document.getElementById(id);
function h(t,p,...k){const e=Object.assign(document.createElement(t),p);e.append(...k);return e}
const num=n=>String(+n.toFixed(2));
const clamp=(v,m)=>Math.min(m,Math.max(0,parseFloat(v)||0));
const standing=(g,c)=>!c?"Awaiting Grades":g>=9?"First Class (Dist.)":g>=6.5?"First Class":g>=5?"Second Class":"Needs Review";
function stats(s){let p=0,c=0;for(const [code,,cr] of CUR[s]){const gp=GP[G[s+code]||"Skip"];if(gp!==null){p+=gp*cr;c+=cr}}return{p,c}}
function result(){let p=0,c=0;
 if(mode===0){const a=clamp(P.pcr,200),b=clamp(P.ccr,200);c=a+b;p=clamp(P.pc,10)*a+clamp(P.cs,10)*b}
 else for(const s of mode===1?SEMS:[one]){const x=stats(s);p+=x.p;c+=x.c}
 return{p,c,g:c?p/c:0}}
function hero(){const r=result();
 $("lbl").textContent=["NEW UPDATED CGPA","OVERALL CGPA","SEMESTER SGPA"][mode];
 $("pill").textContent=standing(r.g,r.c);$("big").textContent=r.g.toFixed(2);
 $("l1").textContent=mode===0?"New Total Credits":"Credits Counted";$("v1").textContent=num(r.c);
 $("l2").textContent="Combined Points";$("v2").textContent=r.p.toFixed(2);
 $("fill").style.width=r.g*10+"%"}
function box(title,sub,fields,qlabel,chips,key){
 const btns=chips.map(([text,val])=>h("button",{type:"button",textContent:text,onclick:()=>{P[key]=String(val);$(key).value=val;paint();hero()}}));
 const paint=()=>btns.forEach((b,i)=>b.setAttribute("aria-pressed",P[key]!==""&&+P[key]===chips[i][1]));
 const inputs=fields.map(([label,k,max,ph])=>{const i=h("input",{id:k,type:"number",inputMode:"decimal",min:0,max,step:"any",value:P[k],placeholder:ph});i.oninput=()=>{P[k]=i.value;paint();hero()};return h("label",{},label,i)});
 paint();
 return h("section",{className:"card"},h("h2",{textContent:title}),h("p",{textContent:sub}),h("div",{className:"fields"},...inputs),h("div",{className:"q",textContent:qlabel}),h("div",{className:"chips"},...btns))}
function ledger(s){const meta=h("p",{});
 const tick=()=>{const x=stats(s);meta.textContent="SGPA "+(x.c?(x.p/x.c).toFixed(2):"—")+" • "+num(x.c)+" credits"};tick();
 return h("section",{className:"card sem"},h("div",{className:"sh"},h("h2",{textContent:s}),meta),...CUR[s].map(([code,title,cr])=>{
  const sel=h("select",{id:"g"+code},...Object.keys(GP).map(g=>new Option(g,g)));sel.value=G[s+code]||"Skip";sel.setAttribute("aria-label","Grade for "+title);
  sel.onchange=()=>{G[s+code]=sel.value;tick();hero()};
  return h("div",{className:"row"},h("div",{},title,h("small",{textContent:code+" • "+num(cr)+" cr"})),sel)}))}
function render(){
 $("tabs").replaceChildren(...["Prev + Curr","Full (Sem 1–8)","Single Sem"].map((t,i)=>{const b=h("button",{textContent:t,onclick:()=>{mode=i;render()}});b.setAttribute("aria-pressed",i===mode);return b}));
 const v=$("view");v.replaceChildren();
 if(mode===0){let sum=0;const after=CR.slice(0,7).map((c,i)=>{sum+=c;return["After Sem "+(i+1)+" ("+num(sum)+")",sum]});
  v.append(h("div",{className:"two"},
   box("1. Previous Standing","Your CGPA & credits before this semester",[["PREV CGPA","pc",10,"8.35"],["TOTAL CREDITS","pcr",200,"89.5"]],"Quick-fill Completed Credits (PSNA R2022):",after,"pcr"),
   box("2. Current Semester","Your new SGPA & credits for this semester",[["CURR SGPA","cs",10,"8.6"],["SEM CREDITS","ccr",200,"23"]],"Quick-fill Semester Credits:",CR.map((c,i)=>["Sem "+(i+1)+" ("+num(c)+")",c]),"ccr")))}
 else if(mode===1)v.append(...SEMS.map(ledger));
 else{const s=h("select",{id:"one"},...SEMS.map(n=>new Option(n,n)));s.value=one;s.onchange=()=>{one=s.value;render()};v.append(h("label",{className:"sem"},"SELECT SEMESTER",s),ledger(one))}
 hero()}
["O","A+","A","B+","B","C","U/RA"].forEach((g,i)=>{const e=h("span",{className:"g",textContent:g+" = "+GP[g]});e.style.color=["#059669","#0d9488","#0284c7","#6366f1","#d97706","#ea580c","#e11d48"][i];$("scale").append(e)});
$("reset").onclick=()=>{P=fresh();G={};render()};
$("theme").onclick=()=>{const r=document.documentElement,d=r.dataset.theme?r.dataset.theme==="dark":matchMedia("(prefers-color-scheme: dark)").matches;r.dataset.theme=d?"light":"dark"};
$("share").onclick=async e=>{const b=e.target,r=result(),text=`PSNACET B.E. CSE (R2022)\n${$("lbl").textContent}: ${r.g.toFixed(2)} / 10.0\nCredits: ${num(r.c)}`;
 try{await navigator.clipboard.writeText(text);b.textContent="Copied"}catch(x){b.textContent="Copy failed"}
 setTimeout(()=>b.textContent="⤴ Share",2000)};
render();
</script>
</body>
</html>
'''

st.iframe(PAGE, height=900)
