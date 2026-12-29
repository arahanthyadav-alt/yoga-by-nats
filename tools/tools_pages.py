"""Breathing tool and health form pages (body + script), used by build_pages.py."""

SHEET_URL = "https://script.google.com/macros/s/AKfycbwH1ZY0lTapdbsO2AUhxlr1Xf80QwD2ggjC0Y_JeJMPLxGYka5PW5tprrx2BtwAYJ58fQ/exec"
WHATSAPP = "919922009105"

# --------------------------------------------------------------------------- breathing tool
BREATHE = {
    "slug": "breathe",
    "title": "Breathe with me: a free guided breathing tool",
    "description": "A free, simple breathing tool from Natasha at Yoga by Nats. Pick a rhythm, follow the circle, and give your nervous system a few calm minutes.",
    "head": """<style>
.tool{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(28px,5vw,72px);align-items:center}
.pick{display:grid;gap:10px;margin:18px 0}
.pick button{all:unset;cursor:pointer;display:block;padding:14px 18px;border-radius:12px;border:1.5px solid var(--line);background:var(--card)}
.pick button b{display:block;font:400 21px Marcellus,Georgia,serif}.pick button span{font-size:15px;color:var(--soft)}
.pick button[aria-pressed=true]{border-color:var(--ink);background:var(--mist)}
.pick button:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
.mins{display:flex;gap:8px;flex-wrap:wrap;margin:6px 0 22px}
.mins button{min-height:44px;padding:0 18px;border-radius:999px;border:1.5px solid var(--ink);background:transparent;color:var(--ink);font:500 15px Jost,sans-serif;cursor:pointer}
.mins button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.stage{display:grid;justify-items:center;gap:18px;text-align:center}
.ring{position:relative;width:min(400px,80vw);aspect-ratio:1;display:grid;place-items:center}
.ring::before{content:"";position:absolute;inset:0;border-radius:50%;border:1px dashed var(--line);border:1px dashed color-mix(in srgb,var(--acc) 55%,transparent)}
.orb{width:100%;height:100%;border-radius:50%;background:var(--acc);background:radial-gradient(circle at 40% 34%,#fffaf1 0,color-mix(in srgb,var(--acc) 35%,#fffaf1) 48%,color-mix(in srgb,var(--acc) 70%,#1c2c4c) 100%);transform:scale(.42);transition-property:transform;transition-timing-function:ease-in-out;box-shadow:0 20px 60px -20px #1c2c4c66}
.say b{font:400 clamp(26px,4vw,34px) Marcellus,Georgia,serif;color:var(--ink)}
.cnt{position:absolute;inset:0;display:grid;place-items:center;font:500 26px Jost,sans-serif;color:#1c2c4c;pointer-events:none}
.left{font-size:15px;color:var(--soft);min-height:1.4em}
.ctrl{display:flex;gap:10px;flex-wrap:wrap;justify-content:center}
@media(max-width:820px){.tool{grid-template-columns:1fr}.stage{order:-1}}
</style>""",
    "body": """<section class="band"><div class="wrap tool">
  <div>
    <div class="crumb"><a href="../">Home</a> / Breathing tool</div>
    <span class="hand">Free tool</span>
    <h1>Breathe with me</h1>
    <figure class="art art-sm">__SEATED__</figure>
    <p class="lead">Pick a rhythm and a time, then follow the circle. Breathe in as it grows, and out as it gets smaller.</p>
    <div class="pick" id="pick" role="group" aria-label="Breathing rhythm"></div>
    <div class="mins" id="mins" role="group" aria-label="How long">
      <button type="button" data-m="1">1 minute</button><button type="button" data-m="3" aria-pressed="true">3 minutes</button><button type="button" data-m="5">5 minutes</button>
    </div>
    <p class="small"><strong>Tip:</strong> add this page to your home screen (Share → Add to Home Screen on iPhone, or ⋮ → Install app on Android) and it works even offline.</p>
    <p class="small">Sit or lie down comfortably and breathe through your nose if you can. If you feel dizzy, stop and breathe normally. Skip the holds if you're pregnant or have high blood pressure.</p>
  </div>
  <div class="stage">
    <div class="ring"><div class="orb" id="orb"></div><span class="cnt" id="count" aria-hidden="true"></span></div>
    <div class="say" aria-live="polite"><b id="phase">Ready</b></div>
    <div class="left" id="left"></div>
    <div class="ctrl"><button class="btn" id="go" type="button">Start</button><button class="btn ghost" id="reset" type="button">Reset</button><button class="btn ghost" id="share" type="button">Share</button></div>
    <p class="small" id="msg"></p>
  </div>
</div></section>
<section class="band cta-band" id="after" hidden><div class="narrow">
  <h2 style="margin-top:0">How do you feel?</h2>
  <p class="soft">If that helped, imagine a whole practice built around what your body needs.</p>
  <div class="row"><a class="btn" href="../#book">Book a free chat</a><a class="btn ghost" href="../#avatar">Find your yoga avatar</a></div>
</div></section>""",
    "script": """<script>
{
const P={
 calm:{name:"Calm",why:"For stress and a busy mind. Long breaths out.",ph:[["Breathe in",4],["Breathe out",6]]},
 box:{name:"Steady",why:"For focus and feeling settled. Four equal sides.",ph:[["Breathe in",4],["Hold",4],["Breathe out",4],["Hold",4]]},
 cool:{name:"Cool down",why:"For when you're wound up or angry. Out twice as long.",ph:[["Breathe in",4],["Breathe out",8]]},
 wake:{name:"Wake up",why:"For low energy. Brisk and even.",ph:[["Breathe in",3],["Breathe out",3]]},
 sleep:{name:"Sleepy",why:"For winding down at night. In, hold, then a long breath out.",ph:[["Breathe in",4],["Hold",7],["Breathe out",8]]}
};
const $=id=>document.getElementById(id);
let key=(location.hash.slice(1) in P)?location.hash.slice(1):"calm",mins=3,run=false,t=0,endAt=0,tick=0,paused=0;
const track=n=>{try{window.goatcounter&&window.goatcounter.count&&window.goatcounter.count({path:n,title:n,event:true})}catch(e){}};
$("pick").innerHTML=Object.entries(P).map(([k,v])=>`<button type="button" data-k="${k}" aria-pressed="${k===key}"><b>${v.name}</b><span>${v.ph.map(p=>p[0].replace("Breathe ","").toLowerCase()+" "+p[1]).join(" · ")}<br>${v.why}</span></button>`).join("");
const fmt=s=>`${Math.floor(s/60)}:${String(Math.floor(s%60)).padStart(2,"0")}`;
function stop(msg){run=false;clearTimeout(t);clearInterval(tick);$("go").textContent="Start";const o=$("orb");o.style.transitionDuration="1.2s";o.style.transform="scale(.42)";$("phase").textContent=msg||"Ready";$("count").textContent="";}
function start(){
 run=true;$("go").textContent="Pause";$("after").hidden=true;endAt=Date.now()+(paused||mins*60000);paused=0;track("breathe-start-"+key);
 tick=setInterval(()=>{const l=Math.max(0,endAt-Date.now());$("left").textContent=fmt(l/1000)+" left";if(l<=0){stop("Well done");$("left").textContent="";$("after").hidden=false;track("breathe-done-"+key)}},250);
 let i=0;const ph=P[key].ph;
 const step=()=>{if(!run)return;const [lab,sec]=ph[i%ph.length],o=$("orb");o.style.transitionDuration=sec+"s";
  if(lab==="Breathe in")o.style.transform="scale(1)";if(lab==="Breathe out")o.style.transform="scale(.42)";
  $("phase").textContent=lab;let n=sec;$("count").textContent=n;
  const c=()=>{if(!run)return;n--;if(n>0){$("count").textContent=n;t=setTimeout(c,1000)}else{i++;step()}};t=setTimeout(c,1000)};
 step();
}
$("pick").addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;key=b.dataset.k;paused=0;stop();$("left").textContent="";
 document.querySelectorAll("#pick button").forEach(x=>x.setAttribute("aria-pressed",x===b));try{history.replaceState(null,"","#"+key)}catch(e){}});
$("mins").addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;mins=+b.dataset.m;paused=0;stop();$("left").textContent="";
 document.querySelectorAll("#mins button").forEach(x=>x.setAttribute("aria-pressed",x===b))});
$("go").addEventListener("click",()=>{if(run){paused=Math.max(0,endAt-Date.now());stop("Paused");$("left").textContent=fmt(paused/1000)+" left"}else start()});
$("reset").addEventListener("click",()=>{paused=0;stop();$("left").textContent=""});
$("share").addEventListener("click",()=>{const url=location.origin+location.pathname+"#"+key,text=`A few calm minutes: the "${P[key].name}" breath, free from Yoga by Nats.`;track("breathe-share");
 if(navigator.share)navigator.share({title:"Breathe with me",text,url}).catch(()=>{});else navigator.clipboard.writeText(text+" "+url).then(()=>$("msg").textContent="Link copied.").catch(()=>$("msg").textContent=url)});
}
</script>""",
}

# --------------------------------------------------------------------------- health form
HEALTH = {
    "slug": "health",
    "title": "Health form: before your first class",
    "description": "A short health form to fill in before your first class with Natasha at Yoga by Nats, so your practice is safe and suits your body.",
    "head": """<meta name="robots" content="noindex">
<style>
form{display:grid;gap:18px;margin-top:20px}
label,fieldset{display:grid;gap:6px;font-size:15px;font-weight:500}
fieldset{border:0;padding:0;margin:0}legend{font-weight:500;margin-bottom:6px;padding:0}
input[type=text],input[type=tel],input[type=email],input[type=number],textarea,select{font:16px Jost,sans-serif;min-height:48px;padding:10px 14px;border-radius:8px;border:1.5px solid var(--line);background:var(--bg);color:var(--ink);width:100%}
textarea{min-height:90px;resize:vertical}
.row2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px}
.chips{display:flex;flex-wrap:wrap;gap:8px}.chips label{display:flex;align-items:center;gap:8px;font-weight:400;border:1px solid var(--line);border-radius:999px;padding:8px 14px;background:var(--card);min-height:44px}
.chk{display:flex;gap:10px;align-items:flex-start;font-weight:400}.chk input,.chips input,.radios input{width:20px;height:20px;flex:none;margin-top:2px;accent-color:#1c2c4c}
.radios{display:flex;flex-wrap:wrap;gap:8px 18px}.radios label{display:flex;gap:8px;align-items:center;font-weight:400;min-height:44px}
.err{color:#b4441f;font-size:14px;min-height:1em;margin:0}
.done{background:var(--mist);border-radius:12px;padding:20px}
@media(max-width:640px){.row2{grid-template-columns:1fr}}
</style>""",
    "body": """<section class="band"><div class="narrow">
  <div class="crumb"><a href="../">Home</a> / Health form</div>
  <span class="hand">Before your first class</span>
  <h1>Your health form</h1>
  <p class="lead">This helps me plan a practice that's safe for your body. It takes about three minutes.</p>
  <p class="small">Only I see your answers. I use them to plan your classes and keep you safe, and you can ask me to delete them at any time.</p>
  <form id="hf" novalidate>
    <div class="row2">
      <label>Your name*<input type="text" id="name" autocomplete="name"></label>
      <label>Age<input type="number" id="age" inputmode="numeric" min="16" max="100"></label>
    </div>
    <div class="row2">
      <label>WhatsApp number*<input type="tel" id="phone" autocomplete="tel" placeholder="+91"></label>
      <label>Email<input type="email" id="email" autocomplete="email"></label>
    </div>
    <label>Have you done yoga before?
      <select id="exp"><option>Never</option><option>A little</option><option>Regularly in the past</option><option>Yes, I practise now</option></select>
    </label>
    <fieldset><legend>Do you have any of these? Tick all that apply.</legend>
      <div class="chips" id="conds">
        <label><input type="checkbox" value="PCOS / PCOD">PCOS / PCOD</label><label><input type="checkbox" value="Thyroid">Thyroid</label><label><input type="checkbox" value="High or low blood pressure">High or low blood pressure</label><label><input type="checkbox" value="Diabetes">Diabetes</label><label><input type="checkbox" value="Heart condition">Heart condition</label><label><input type="checkbox" value="Asthma">Asthma</label><label><input type="checkbox" value="Back or neck problems">Back or neck problems</label><label><input type="checkbox" value="Knee or hip problems">Knee or hip problems</label><label><input type="checkbox" value="Migraines">Migraines</label>
      </div>
    </fieldset>
    <label>Any injuries, surgeries or pain right now? Anything else about your health I should know?<textarea id="details"></textarea></label>
    <fieldset><legend>Are you pregnant, or have you had a baby in the last six months?</legend>
      <div class="radios"><label><input type="radio" name="preg" value="No" checked>No</label><label><input type="radio" name="preg" value="Pregnant">I'm pregnant</label><label><input type="radio" name="preg" value="Had a baby in the last 6 months">I've had a baby recently</label></div>
    </fieldset>
    <fieldset><legend>Has a doctor ever told you to avoid certain kinds of exercise?</legend>
      <div class="radios"><label><input type="radio" name="doc" value="No" checked>No</label><label><input type="radio" name="doc" value="Yes">Yes</label><label><input type="radio" name="doc" value="Not sure">Not sure</label></div>
    </fieldset>
    <label>What are you hoping yoga will help with?<textarea id="goals" style="min-height:70px"></textarea></label>
    <div class="box" style="margin:6px 0">
      <h2 style="margin-top:0;font-size:23px">Class policies</h2>
      <ul class="small" style="margin:0">
        <li>Please cancel or reschedule at least 12 hours before your class.</li>
        <li>If you miss a class or cancel late, you get one free reschedule. After that, the class counts as used.</li>
        <li>Classes aren't refundable, but they can always be rescheduled.</li>
      </ul>
    </div>
    <label class="chk"><input type="checkbox" id="c1">I understand yoga is not medical treatment, and I'll keep my doctor informed about my health.</label>
    <label class="chk"><input type="checkbox" id="c2">I'll stop if anything hurts, and I'll tell Natasha if my health changes.</label>
    <label class="chk"><input type="checkbox" id="c3">I've read the class policies above.</label>
    <p class="err" id="err" role="alert"></p>
    <button class="btn" type="submit" id="send">Send my health form</button>
  </form>
  <div class="done" id="done" hidden role="status">
    <h3 style="margin-top:0">Thank you, that's everything.</h3>
    <p>I'll read it before our first class. If anything changes, just message me.</p>
    <p class="small" id="waLine">Want to send me a copy on WhatsApp too? <a id="wa" href="#">Open WhatsApp</a></p>
  </div>
</div></section>""",
    "script": """<script>
{
const SHEET="__SHEET__",WA="__WA__",$=id=>document.getElementById(id);
const track=n=>{try{window.goatcounter&&window.goatcounter.count&&window.goatcounter.count({path:n,title:n,event:true})}catch(e){}};
$("hf").addEventListener("submit",e=>{
 e.preventDefault();const v=id=>$(id).value.trim(),err=(m,id)=>{$("err").textContent=m;if(id)$(id).focus()};
 const name=v("name"),phone=v("phone"),email=v("email"),digits=phone.replace(/\\D/g,"");
 if(!name)return err("Please add your name.","name");
 if(digits.length<10||digits.length>13)return err("Please add your WhatsApp number (10 digits, with country code if outside India).","phone");
 if(email&&!/^\\S+@\\S+\\.\\S+$/.test(email))return err("That email doesn't look right.","email");
 if(!($("c1").checked&&$("c2").checked&&$("c3").checked))return err("Please tick the three boxes at the end to continue.","c1");
 $("err").textContent="";
 const conds=[...document.querySelectorAll("#conds input:checked")].map(x=>x.value);
 const radio=n=>document.querySelector(`input[name=${n}]:checked`).value;
 const d={type:"health",name,phone,email,age:v("age"),experience:v("exp"),conditions:conds.join(", "),details:v("details"),pregnancy:radio("preg"),doctorAdvice:radio("doc"),goals:v("goals"),consent:"Yes"};
 fetch(SHEET,{method:"POST",mode:"no-cors",keepalive:true,headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify(d)}).catch(()=>{});
 track("health-form");
 const msg=`Hi Natasha, I've filled in my health form.\\n\\nName: ${name}\\nAge: ${d.age||"-"}\\nYoga before: ${d.experience}\\nConditions: ${d.conditions||"None"}\\nInjuries/other: ${d.details||"-"}\\nPregnancy: ${d.pregnancy}\\nDoctor said to avoid exercise: ${d.doctorAdvice}\\nHoping for: ${d.goals||"-"}`;
 $("wa").href=`https://wa.me/${WA}?text=${encodeURIComponent(msg)}`;$("wa").target="_blank";$("wa").rel="noopener";
 $("hf").hidden=true;$("done").hidden=false;$("done").scrollIntoView({block:"center"});
});
}
</script>""".replace("__SHEET__", SHEET_URL).replace("__WA__", WHATSAPP),
}
