(function(){
"use strict";
var FR={
"nav.home":"Accueil","nav.skills":"Skills","nav.gh":"GitHub","nav.contact":"Contact","skip":"Aller au contenu",
"home.eyebrow":"Brain972","home.h1":"Ne suivez pas le troupeau. <em>Pensez autrement.</em>","home.lead":"Nous ne vendons pas de l'IA. Nous résolvons des problèmes.",
"home.cta1":"Voir nos Skills","home.sk.h":"Skills","home.s1.cta":"Découvrir Fine Print","home.s1.dl":"Télécharger (ZIP)","home.free":"Gratuit, open source (MIT), sans inscription.",
"home.s1.h":"Brain972 Fine Print","home.s1.p":"Un Skill gratuit qui aide un assistant IA à vous faire comprendre un contrat en 30 secondes : ce que vous payez, la durée, comment partir, les 3 points à surveiller. Puis, si vous le demandez, l'analyse complète avec la citation exacte de chaque clause.",
"home.s2.h":"Notre principe","home.s2.p":"Don't sell AI. Solve problems. On ne construit que ce qui règle un vrai problème, on dit ce qui a été testé et ce qui ne l'a pas été.",
"home.s3.h":"Respect de votre vie privée","home.s3.p":"Pas d'inscription, pas de clé d'API, pas de mesure d'audience, aucun contrat collecté. Le site ne reçoit rien de ce que vous lisez ou copiez. Votre choix de langue reste uniquement dans votre navigateur.",
"fp.eyebrow":"Skill gratuit et open source","fp.h1":"Comprenez votre contrat en 30 secondes. <em>Avant de signer.</em>","fp.lead":"Donnez votre contrat à votre assistant IA. Brain972 Fine Print répond en environ 150 mots : ce que vous payez, la durée, les frais en plus, comment partir, les 3 points à surveiller et les questions à poser. Envie d'aller plus loin ? Demandez l'analyse complète, avec les citations exactes.",
"fp.dl":"Télécharger le Skill (ZIP)","fp.copy":"Copier les instructions","fp.gh":"Voir sur GitHub","fp.copied":"Instructions copiées ! Collez-les dans votre assistant.","fp.copyfail":"Copie impossible ici : ouvrez le fichier et copiez-le à la main.",
"fp.disc":"Brain972 Fine Print aide à comprendre un contrat. Ce n'est pas un conseil juridique et cela ne remplace pas un avocat. Il ne peut jamais garantir qu'un contrat est sans risque.",
"fp.inst.h":"Installer en 2 minutes","fp.inst.p":"Choisissez votre assistant. Dans le doute, prenez le copier-coller : aucune installation.","fp.t.a":"Votre assistant","fp.t.w":"Que faire","fp.t.v":"Vérifié par nous ?",
"fp.r1.a":"Tout assistant de discussion (ChatGPT, Claude, Gemini, autres)","fp.r1.w":"Cliquez sur « Copier les instructions » ci-dessus, collez-les dans une nouvelle conversation, puis envoyez votre contrat (texte, PDF ou photo).","fp.r1.v":"✅ Avec un modèle Claude sur 2 contrats (v1.1). ⚠️ Non testé sur ChatGPT ni Gemini.",
"fp.r2.a":"Claude (claude.ai et application de bureau)","fp.r2.w":"Téléchargez le ZIP sans le décompresser. Activez l'exécution de code (Paramètres, Capacités), puis Personnaliser, Skills, et importez le ZIP.","fp.r2.v":"✅ Structure du ZIP vérifiée selon la documentation d'Anthropic. ⚠️ Import non exécuté par nous dans l'application Claude.",
"fp.r3.a":"Claude Code","fp.r3.w":"Copiez le dossier skills/brain972-fine-print dans ~/.claude/skills/brain972-fine-print.","fp.r3.v":"⚠️ Chemin documenté, non exécuté par nous.",
"fp.r4.a":"Codex, Cursor, VS Code avec Copilot","fp.r4.w":"Copiez le même dossier dans le dossier de Skills de l'outil (voir le guide).","fp.r4.v":"⚠️ Documenté par les éditeurs, non exécuté par nous.",
"fp.r5.a":"ChatGPT, Gemini","fp.r5.w":"Utilisez le copier-coller. Nous n'avons pas trouvé de moyen documenté d'importer un Skill autonome dans leurs applications : pas d'installation native annoncée.","fp.r5.v":"⚠️ Non testé.",
"fp.how.h":"Comment l'utiliser","fp.how.1h":"1. Copier-coller","fp.how.1p":"Le plus simple. Cliquez sur « Copier les instructions », collez-les dans ChatGPT, Claude, Gemini ou autre, puis envoyez votre contrat.","fp.how.2h":"2. Télécharger le ZIP","fp.how.2p":"Pour les applications qui acceptent un Skill au format ZIP.","fp.how.3h":"3. Installer le dossier","fp.how.3p":"Pour les assistants qui gèrent les Agent Skills (Claude Code, Codex, Cursor…). Voir le guide.",
"fp.guide":"Guide d'installation complet",
"fp.levels.h":"Trois niveaux d'attention","fp.green":"VERT : aucun point préoccupant identifié dans la clause examinée (jamais « sans risque »).","fp.orange":"ORANGE : point nécessitant une attention particulière.","fp.red":"ROUGE : risque important à examiner avant de signer.",
"fp.demo.h":"Démonstration interactive","fp.demo.flag":"DÉMONSTRATION","fp.demo.note":"Ceci est un exemple écrit à l'avance sur un contrat fictif, pas une analyse en direct : aucune IA n'est connectée à cette page et rien de ce que vous faites ici n'est envoyé. Les textes viennent d'une vraie conversation en deux temps avec le Skill et un modèle Claude (réponse rapide, puis « analyse complète ») ; le détail est réorganisé clause par clause et légèrement raccourci. Exemple en français, sur un bon de commande de canapé.",
"fp.demo.pick":"Analyse détaillée : cliquez sur une clause du contrat fictif pour voir comment le Skill la présente.","fp.demo.contract":"CONTRAT FICTIF — Canapé « Exemple Confort »","fp.demo.exact":"Mots exacts du contrat","fp.demo.what":"Ce que dit et signifie la clause","fp.demo.you":"Pour vous","fp.demo.neg":"Formulation à négocier",
"fp.test.h":"Ce qui a été testé, et ce qui ne l'a pas été","fp.test.p":"13 contrats fictifs, quatre conditions (sans le Skill, v1.0.1, v1.1 rapide, v1.1 complète), notées en aveugle par une seconde IA. La réponse rapide fait 157 mots en médiane (environ 40 secondes de lecture à 238 mots par minute) ; elle signale clairement 37 des 40 risques majeurs et en signale 3 partiellement, aucun n'est oublié, mais elle ne couvre qu'une partie des points (63 sur 103 clairement) : le reste est dans l'analyse complète. Un bon assistant trouve déjà presque tous les pièges sans le Skill ; le Skill apporte des citations exactes, un format stable et une réponse courte par défaut. Une exécution par contrat, même famille de modèles pour les réponses et les juges : lisez les limites. ChatGPT, Gemini et l'installation via chaque application n'ont pas été testés par nous.","fp.test.link":"Résultats détaillés et limites",
"fp.star":"Ce projet vous a aidé ? Le meilleur soutien est gratuit : mettez une étoile au dépôt GitHub.","fp.star.btn":"Mettre une étoile",
"fp.speed":"Environ 150 mots, soit 30 à 40 secondes de lecture. Texte, PDF ou photo si votre assistant les accepte.",
"fp.steps.h":"Débutant avec l'IA ? Trois étapes",
"fp.st1h":"1. Ouvrez un assistant IA",
"fp.st1p":"ChatGPT, Claude, Gemini ou un autre. Une nouvelle conversation suffit.",
"fp.st2h":"2. Collez les instructions",
"fp.st2p":"Cliquez sur « Copier les instructions » plus haut, collez dans la conversation et envoyez. Vous n'avez rien d'autre à écrire.",
"fp.st3h":"3. Envoyez votre contrat",
"fp.st3p":"Collez le texte, joignez le PDF ou une photo. Vous recevez la réponse rapide. Répondez « analyse complète » pour aller plus loin.",
"fp.steps.note":"Aucune installation, aucun compte chez nous, rien n'est envoyé à ce site.",
"fp.demo.tabq":"Résultat rapide",
"fp.demo.tabf":"Analyse détaillée",
"fp.demo.tabs":"Deux niveaux de lecture",
"fp.demo.user":"Vous",
"fp.demo.ai":"Assistant avec le Skill",
"fp.demo.reply":"Répondre « analyse complète »",
"fp.demo.back":"← Retour au résultat rapide",
"fp.demo.meta":"{w} mots · environ {s} s de lecture (à 238 mots par minute)",
"fp.demo.ref":"Où",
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
var sel=0,tab="quick";
function fmt(x){return esc(x).replace(/\*\*([^*]+)\*\*/g,"<b>$1</b>").replace(/\*([^*]+)\*/g,"<i>$1</i>");}
function nwords(x){var a=x.split(/\s+/),n=0;for(var i=0;i<a.length;i++)if(/[A-Za-zÀ-ÿ0-9]/.test(a[i]))n++;return n;}
window.renderDemo=function(){
 var D=(lang==="fr"&&window.BRAIN972_DEMO_FR)?window.BRAIN972_DEMO_FR:window.BRAIN972_DEMO,list=document.getElementById("clauses"),panel=document.getElementById("panel"),tabs=document.getElementById("demotabs"),qv=document.getElementById("demoquick"),fv=document.getElementById("demofull");
 if(!D||!list||!tabs||!qv||!fv)return;
 var C=D.clauses;
 if(sel>=C.length)sel=0;
 var LV={red:["RED","ROUGE"],orange:["ORANGE","ORANGE"],green:["GREEN","VERT"]};
 var i=lang==="fr"?1:0,h="";
 tabs.setAttribute("aria-label",t("fp.demo.tabs","Two reading levels"));
 tabs.innerHTML='<button type="button" role="tab" class="tab" data-tab="quick" aria-selected="'+(tab==="quick")+'">'+t("fp.demo.tabq","Quick result")+'</button><button type="button" role="tab" class="tab" data-tab="full" aria-selected="'+(tab==="full")+'">'+t("fp.demo.tabf","Detailed analysis")+'</button>';
 qv.hidden=tab!=="quick";fv.hidden=tab!=="full";
 var w=nwords(D.quick),sec=Math.round(w/238*60);
 qv.innerHTML='<div class="chat"><div class="bubble user"><span class="who">'+t("fp.demo.user","You")+'</span>'+esc(D.ask)+'</div><div class="bubble ai"><span class="who">'+t("fp.demo.ai","Assistant with the Skill")+'</span><div class="quick">'+fmt(D.quick)+'</div></div></div><p class="small meta">'+t("fp.demo.meta","{w} words · about {s} s to read (at 238 words per minute)").replace("{w}",w).replace("{s}",sec)+'</p><button type="button" class="btn ghost" data-act="full">'+t("fp.demo.reply","Reply “full analysis”")+'</button>';
 C.forEach(function(c,idx){
  h+='<button type="button" class="clause" data-i="'+idx+'" aria-pressed="'+(idx===sel?"true":"false")+'"><span class="lv '+c.level+'">'+(c.level==="red"?"🔴":c.level==="orange"?"🟠":"🟢")+" "+LV[c.level][i]+'</span><b>'+c.n+'. '+esc(c.title)+'.</b> '+esc(c.text)+'</button>';
 });
 list.innerHTML=h;
 var c=C[sel];
 var p='<span class="tag '+c.level+'">'+(c.level==="red"?"🔴":c.level==="orange"?"🟠":"🟢")+" "+LV[c.level][i]+'</span> <b>'+esc(c.topic)+'</b> <span class="small">· '+esc(c.ref)+'</span>';
 if(c.quote!=="—")p+='<p class="small tight">'+t("fp.demo.exact","Exact words from the contract")+'</p><blockquote>'+esc(c.quote)+'</blockquote>';
 p+='<dl><dt>'+t("fp.demo.what","What the clause says and means")+'</dt><dd>'+esc(c.fact)+'</dd>';
 if(c.cons!=="—")p+='<dt>'+t("fp.demo.you","For you")+'</dt><dd>'+esc(c.cons)+'</dd>';
 if(c.neg!=="—")p+='<dt>'+t("fp.demo.neg","Wording to negotiate")+'</dt><dd><em>'+esc(c.neg)+'</em></dd>';
 p+='</dl><button type="button" class="btn ghost" data-act="quick">'+t("fp.demo.back","← Back to the quick result")+'</button>';
 panel.innerHTML=p;
};
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
document.addEventListener("click",function(e){
 var b=e.target.closest&&e.target.closest("[data-copy]");if(b){copyPrompt(b);return;}
 var tb=e.target.closest&&e.target.closest("[data-tab]");if(tb){tab=tb.getAttribute("data-tab");window.renderDemo();var nt=document.querySelector('[data-tab="'+tab+'"]');if(nt)nt.focus();return;}
 var ac=e.target.closest&&e.target.closest("[data-act]");if(ac){tab=ac.getAttribute("data-act");window.renderDemo();var tt=document.querySelector('[data-tab="'+tab+'"]');if(tt)tt.focus();return;}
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
