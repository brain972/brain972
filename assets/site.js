(function(){
"use strict";
var FR={
"nav.home":"Accueil","nav.skills":"Skills","nav.gh":"GitHub","nav.contact":"Contact","skip":"Aller au contenu",
"home.eyebrow":"Brain972","home.h1":"Ne suivez pas le troupeau. <em>Pensez autrement.</em>","home.lead":"Nous ne vendons pas de l'IA. Nous résolvons des problèmes.",
"home.cta1":"Voir nos Skills","home.sk.h":"Skills","home.s1.cta":"Découvrir Fine Print","home.s1.dl":"Télécharger (ZIP)","home.free":"Gratuit, open source (MIT), sans inscription.",
"home.s1.h":"Brain972 Fine Print","home.s1.p":"Un Skill gratuit qui aide un assistant IA à expliquer un contrat et ses petites lignes en langage courant, avec la citation exacte de chaque clause et trois niveaux d'attention : vert, orange, rouge.",
"home.s2.h":"Notre principe","home.s2.p":"Don't sell AI. Solve problems. On ne construit que ce qui règle un vrai problème, on dit ce qui a été testé et ce qui ne l'a pas été.",
"home.s3.h":"Respect de votre vie privée","home.s3.p":"Pas d'inscription, pas de clé d'API, pas de mesure d'audience, aucun contrat collecté. Le site ne reçoit rien de ce que vous lisez ou copiez. Votre choix de langue reste uniquement dans votre navigateur.",
"fp.eyebrow":"Skill gratuit et open source","fp.h1":"Comprenez ce que vous signez. <em>Avant de signer.</em>","fp.lead":"Donnez un contrat à votre assistant IA (texte, PDF ou photo si votre assistant les accepte). Il l'explique en langage courant, cite chaque clause mot pour mot et vous prépare les questions à poser.",
"fp.dl":"Télécharger le Skill (ZIP)","fp.copy":"Copier les instructions","fp.gh":"Voir sur GitHub","fp.copied":"Instructions copiées ! Collez-les dans votre assistant.","fp.copyfail":"Copie impossible ici : ouvrez le fichier et copiez-le à la main.",
"fp.disc":"Brain972 Fine Print aide à comprendre un contrat. Ce n'est pas un conseil juridique et cela ne remplace pas un avocat. Il ne peut jamais garantir qu'un contrat est sans risque.",
"fp.inst.h":"Installer en 2 minutes","fp.inst.p":"Choisissez votre assistant. Dans le doute, prenez le copier-coller : aucune installation.","fp.t.a":"Votre assistant","fp.t.w":"Que faire","fp.t.v":"Vérifié par nous ?",
"fp.r1.a":"Tout assistant de discussion (ChatGPT, Claude, Gemini, autres)","fp.r1.w":"Cliquez sur « Copier les instructions » ci-dessus, collez-les dans une nouvelle conversation, puis envoyez votre contrat (texte, PDF ou photo).","fp.r1.v":"✅ Avec un modèle Claude sur 3 contrats. ⚠️ Non testé sur ChatGPT ni Gemini.",
"fp.r2.a":"Claude (claude.ai et application de bureau)","fp.r2.w":"Téléchargez le ZIP sans le décompresser. Activez l'exécution de code (Paramètres, Capacités), puis Personnaliser, Skills, et importez le ZIP.","fp.r2.v":"✅ Structure du ZIP vérifiée selon la documentation d'Anthropic. ⚠️ Import non exécuté par nous dans l'application Claude.",
"fp.r3.a":"Claude Code","fp.r3.w":"Copiez le dossier skills/brain972-fine-print dans ~/.claude/skills/brain972-fine-print.","fp.r3.v":"⚠️ Chemin documenté, non exécuté par nous.",
"fp.r4.a":"Codex, Cursor, VS Code avec Copilot","fp.r4.w":"Copiez le même dossier dans le dossier de Skills de l'outil (voir le guide).","fp.r4.v":"⚠️ Documenté par les éditeurs, non exécuté par nous.",
"fp.r5.a":"ChatGPT, Gemini","fp.r5.w":"Utilisez le copier-coller. Nous n'avons pas trouvé de moyen documenté d'importer un Skill autonome dans leurs applications : pas d'installation native annoncée.","fp.r5.v":"⚠️ Non testé.",
"fp.how.h":"Comment l'utiliser","fp.how.1h":"1. Copier-coller","fp.how.1p":"Le plus simple. Cliquez sur « Copier les instructions », collez-les dans ChatGPT, Claude, Gemini ou autre, puis envoyez votre contrat.","fp.how.2h":"2. Télécharger le ZIP","fp.how.2p":"Pour les applications qui acceptent un Skill au format ZIP.","fp.how.3h":"3. Installer le dossier","fp.how.3p":"Pour les assistants qui gèrent les Agent Skills (Claude Code, Codex, Cursor…). Voir le guide.",
"fp.guide":"Guide d'installation complet",
"fp.levels.h":"Trois niveaux d'attention","fp.green":"VERT : aucun point préoccupant identifié dans la clause examinée (jamais « sans risque »).","fp.orange":"ORANGE : point nécessitant une attention particulière.","fp.red":"ROUGE : risque important à examiner avant de signer.",
"fp.demo.h":"Démonstration interactive","fp.demo.flag":"DÉMONSTRATION","fp.demo.note":"Ceci est un exemple écrit à l'avance sur un contrat fictif, pas une analyse en direct : aucune IA n'est connectée à cette page et rien de ce que vous faites ici n'est envoyé. Les textes viennent d'une vraie exécution du Skill par un modèle Claude, raccourcie. Exemple en français, sur un bon de commande de canapé fictif.",
"fp.demo.pick":"Cliquez sur une clause du contrat fictif pour voir comment le Skill la présente.","fp.demo.contract":"CONTRAT FICTIF — Canapé « Exemple Confort »","fp.demo.exact":"Mots exacts du contrat","fp.demo.what":"Ce que dit et signifie la clause","fp.demo.you":"Pour vous","fp.demo.neg":"Formulation à négocier",
"fp.test.h":"Ce qui a été testé, et ce qui ne l'a pas été","fp.test.p":"10 contrats fictifs, avec et sans le Skill, notés en aveugle. Un bon assistant trouve déjà presque tous les pièges sans le Skill. Le Skill apporte surtout des citations exactes, l'échelle à trois niveaux et l'absence d'affirmations juridiques sans source ; il rend les réponses plus longues. ChatGPT, Gemini et l'installation via chaque application n'ont pas été testés par nous.","fp.test.link":"Résultats détaillés et limites",
"fp.star":"Ce projet vous a aidé ? Le meilleur soutien est gratuit : mettez une étoile au dépôt GitHub.","fp.star.btn":"Mettre une étoile",
"contact":"Contact","footer.free":"Gratuit. Open source (MIT). Aucune inscription, aucune collecte de données.","footer.sig":"Don't follow the herd. Think differently."};
var KEY="b972-lang",stored=null,asked=(/[?&]lang=(fr|en)/.exec(location.search)||[])[1];
try{stored=localStorage.getItem(KEY);}catch(e){}
function remember(l){try{localStorage.setItem(KEY,l);}catch(e){}}
if(asked)remember(asked);
var lang=asked||((stored==="fr"||stored==="en")?stored:"")||((navigator.language||"en").slice(0,2)==="fr"?"fr":"en");
var EN={};
function apply(l){
 document.documentElement.lang=l;
 var nodes=document.querySelectorAll("[data-i18n]");
 for(var i=0;i<nodes.length;i++){var k=nodes[i].getAttribute("data-i18n");
  if(!(k in EN))EN[k]=nodes[i].innerHTML;
  nodes[i].innerHTML=(l==="fr"&&FR[k])?FR[k]:EN[k];}
 var b=document.getElementById("lang");if(b){b.textContent=l==="fr"?"EN":"FR";b.setAttribute("aria-label",l==="fr"?"Switch to English":"Passer en français");}
 var lk=document.querySelectorAll("[data-href-fr]");
 for(var m=0;m<lk.length;m++){if(!lk[m].hasAttribute("data-href-en"))lk[m].setAttribute("data-href-en",lk[m].getAttribute("href"));lk[m].setAttribute("href",lk[m].getAttribute(l==="fr"?"data-href-fr":"data-href-en"));}
 if(l!==lang)sel=0;
 lang=l;
 if(window.renderDemo)window.renderDemo();
}
function t(k,en){return(lang==="fr"&&FR[k])?FR[k]:en;}
var toastEl;
function toast(msg){
 if(!toastEl){toastEl=document.createElement("div");toastEl.className="toast";toastEl.setAttribute("role","status");document.body.appendChild(toastEl);}
 toastEl.textContent=msg;toastEl.classList.add("show");setTimeout(function(){toastEl.classList.remove("show");},3200);
}
var cache={};
function getText(url){
 if(cache[url])return cache[url];
 cache[url]=fetch(url,{cache:"no-cache"}).then(function(r){if(!r.ok)throw new Error(r.status);return r.text();}).then(function(x){cache[url]={text:x};return cache[url];},function(e){delete cache[url];throw e;});
 return cache[url];
}
function writeText(txt,done,fail){
 function fallback(){
  var ta=document.createElement("textarea");ta.value=txt;ta.setAttribute("readonly","");ta.className="sr";document.body.appendChild(ta);ta.select();ta.setSelectionRange(0,txt.length);
  var ok=false;try{ok=document.execCommand("copy");}catch(e){}document.body.removeChild(ta);
  if(ok)done();else fail();
 }
 if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(txt).then(done,fallback);}else fallback();
}
function copyPrompt(btn){
 var url=btn.getAttribute("data-src");
 var done=function(){toast(t("fp.copied","Instructions copied! Paste them into your assistant."));};
 var fail=function(){toast(t("fp.copyfail","Could not copy here: open the file and copy it by hand."));};
 var c=cache[url];
 if(c&&c.text){writeText(c.text,done,fail);return;}
 getText(url).then(function(x){writeText(x.text,done,fail);},fail);
}
function preload(){var b=document.querySelector("[data-copy]");if(b)getText(b.getAttribute("data-src")).catch(function(){});}
var sel=0;
window.renderDemo=function(){
 var D=(lang==="fr"&&window.BRAIN972_DEMO_FR)?window.BRAIN972_DEMO_FR:window.BRAIN972_DEMO,list=document.getElementById("clauses"),panel=document.getElementById("panel");
 if(!D||!list)return;
 if(sel>=D.length)sel=0;
 var LV={red:["RED","ROUGE"],orange:["ORANGE","ORANGE"],green:["GREEN","VERT"]};
 var i=lang==="fr"?1:0,h="";
 D.forEach(function(c,idx){
  h+='<button type="button" class="clause" data-i="'+idx+'" aria-pressed="'+(idx===sel?"true":"false")+'"><span class="lv '+c.level+'">'+(c.level==="red"?"🔴":c.level==="orange"?"🟠":"🟢")+" "+LV[c.level][i]+'</span><b>'+c.n+'. '+esc(c.title)+'.</b> '+esc(c.text)+'</button>';
 });
 list.innerHTML=h;
 var c=D[sel];
 var p='<span class="tag '+c.level+'">'+(c.level==="red"?"🔴":c.level==="orange"?"🟠":"🟢")+" "+LV[c.level][i]+'</span> <b>'+esc(c.topic)+'</b> <span class="small">· Art. '+c.n+'</span>';
 if(c.quote!=="—")p+='<p class="small tight">'+t("fp.demo.exact","Exact words from the contract")+'</p><blockquote>'+esc(c.quote)+'</blockquote>';
 p+='<dl><dt>'+t("fp.demo.what","What the clause says and means")+'</dt><dd>'+esc(c.fact)+'</dd>';
 if(c.cons!=="—")p+='<dt>'+t("fp.demo.you","For you")+'</dt><dd>'+esc(c.cons)+'</dd>';
 if(c.neg!=="—")p+='<dt>'+t("fp.demo.neg","Wording to negotiate")+'</dt><dd><em>'+esc(c.neg)+'</em></dd>';
 p+='</dl>';
 panel.innerHTML=p;
};
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
document.addEventListener("click",function(e){
 var b=e.target.closest&&e.target.closest("[data-copy]");if(b){copyPrompt(b);return;}
 var c=e.target.closest&&e.target.closest(".clause");if(c){sel=+c.getAttribute("data-i");window.renderDemo();var nb=document.querySelector('.clause[data-i="'+sel+'"]');if(nb)nb.focus();return;}
 if(e.target.id==="lang"){var nl=lang==="fr"?"en":"fr";apply(nl);remember(nl);}
});
function logoAnim(){
 var st=document.querySelector(".logo-stage"),v=st&&st.querySelector("video");if(!v)return;
 var src=v.querySelectorAll("source"),mq=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)");
 function still(){st.classList.add("no-anim");try{v.pause();}catch(e){}}
 function go(){var q=v.play();if(q&&q.catch)q.catch(function(){});}
 if(mq&&mq.matches){v.removeAttribute("autoplay");v.preload="none";for(var i=0;i<src.length;i++)src[i].removeAttribute("src");try{v.load();}catch(e){}still();return;}
 if(src.length)src[src.length-1].addEventListener("error",still);
 if(mq&&mq.addEventListener)mq.addEventListener("change",function(){if(mq.matches)still();else{st.classList.remove("no-anim");go();}});
 if("IntersectionObserver" in window){new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)go();else v.pause();});}).observe(v);}
 go();
}
document.addEventListener("DOMContentLoaded",function(){apply(lang);preload();logoAnim();});
})();
