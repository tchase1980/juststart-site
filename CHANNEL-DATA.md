# Views per post on every channel (Tim, 27 Dec 2026)
Tim wants to know which hooks, content and edits work on ALL channels, not only the podcast ones. `channel-posts.json` holds the views of each post, read weekly from Tim's
computer (Chrome). OpusClip has no view counts, but it records which clip each post was, so the two are joined by link.

## Channels
- Just Start: tt:juststartpodcastc, tt:timchaseclips, tt:foundermotivation, tt:brightonentrepren, ig:just.startpod, yt:JustStartPodClips
- Tim: tt:timchasestriver, ig:timchasetc, yt:TCChase
- Striver: tt:striver.football, tt:striveaid.official, ig:striver_app, ig:striver.football, ig:striver.brasil, yt:strivertv
- Eleanor: tt:itseleanorhall, ig:itseleanorhall
LinkedIn shows no public views per post, so it is left out: say so rather than estimate.

## Reading (read-only: never like, follow, comment, post or change anything)
Use one tab. Read posts from the last 45 days (SINCE below). Poll every 10 seconds until `__d` is 1, for up to 3 minutes. Never write 0 for a post that couldn't be read.
**TikTok**: open https://www.tiktok.com/@HANDLE and run (views load about 20 seconds after the page, so it keeps passing over the grid until they are all there):
```
window.__s={};window.__d=0;window.__T=id=>Number(BigInt(id)>>32n)*1000;window.SINCE=Date.now()-45*864e5;const H='HANDLE',W=ms=>new Promise(r=>setTimeout(r,ms));const G=()=>document.querySelectorAll('[data-e2e="video-views"]').forEach(e=>{const h=e.closest('a')?.href||'';const m=h.match(/@([^/]+)\/(?:video|photo)\/(\d+)/);const t=e.textContent.trim();if(m&&m[1]===H&&(t||!__s[m[2]]))__s[m[2]]=t});(async()=>{await W(4000);let same=0,p=-1;for(let i=0;i<150&&same<6;i++){G();if(Object.keys(__s).filter(id=>__T(id)<SINCE).length>12)break;scrollTo(0,document.body.scrollHeight);await W(1200);const n=Object.keys(__s).length;same=n===p?same+1:0;p=n}for(let k=0;k<12;k++){for(let y=0;y<=document.body.scrollHeight;y+=600){scrollTo(0,y);await W(250);G()}if(!Object.entries(__s).some(([id,v])=>__T(id)>=SINCE&&!v))break;await W(5000)}__d=1})();'go'
```
**Instagram**: open https://www.instagram.com/HANDLE/reels/ and run:
```
window.__s={};window.__d=0;window.SINCE=Date.now()-45*864e5;window.__T=c=>{const A='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_';let n=0n;for(const x of c)n=n*64n+BigInt(A.indexOf(x));return Number(n>>23n)+1314220021721};const W=ms=>new Promise(r=>setTimeout(r,ms));(async()=>{await W(4000);let same=0,p=-1;for(let i=0;i<150&&same<6;i++){document.querySelectorAll('a[href*="/reel/"]').forEach(a=>{const c=(a.getAttribute('href').match(/\/reel\/([\w-]+)/)||[])[1];const t=a.innerText.split('\n').map(s=>s.trim()).filter(Boolean);const v=t[t.length-1]||'';if(c&&(v||!__s[c]))__s[c]=v});if(Object.keys(__s).filter(c=>__T(c)<SINCE).length>12)break;scrollTo(0,document.body.scrollHeight);await W(1300);const n=Object.keys(__s).length;same=n===p?same+1:0;p=n}__d=1})();'go'
```
**Show the result (TikTok and Instagram)**, then read it with get_page_text, because longer script results are cut off:
```
const o=Object.entries(__s).filter(([id])=>__T(id)>=SINCE);document.body.innerHTML='<main><article><pre></pre></article></main>';document.querySelector('pre').textContent=o.map(x=>x[0]+'='+x[1].replace(/\s/g,'')).join(' ');o.length+' posts, '+o.filter(x=>!x[1]).length+' without views'
```
**YouTube** (Shorts and videos): open https://www.youtube.com/@HANDLE/shorts and run, then show `__r` the same way (put it in a `<pre>`):
```
window.__r=null;window.__d=0;(async()=>{const t=await (await fetch('https://www.youtube.com/@HANDLE/shorts')).text();const u=await (await fetch('https://www.youtube.com/@HANDLE/videos')).text();const S=x=>[...new Set([...x.matchAll(/"videoId":"([\w-]{11})"/g)].map(m=>m[1]))].slice(0,60);const out=[];for(const v of new Set([...S(t),...S(u)])){try{const h=await (await fetch('https://www.youtube.com/watch?v='+v)).text();const g=r=>(h.match(r)||[])[1];const day=(g(/"publishDate":"([^"]+)"/)||'');const n=g(/"viewCount":"(\d+)"/);if(n&&Date.parse(day)>=Date.now()-45*864e5)out.push(v+'@'+new Date(day).toISOString().slice(0,16)+'Z='+n)}catch(e){}}window.__r=out.join(' ');window.__d=1})();'go'
```
## Saving
Write a text file with one line per channel, `<key> id=views id=views ...`, copied exactly from the page, then `python3 tools/update_channel_posts.py <file>`.
Check the counts it prints, commit only `channel-posts.json` with the message "Channel posts: weekly reading" and push to main. If a channel couldn't be read, leave its line out and say so.

## Joining to clips and edits
Page through `opusclip_list_scheduled_posts` and match `post_url` / `platform_post_id` to the post's link (the id at the end). That gives the clip, its caption and project; `opusclip_describe_clip`
and `opusclip_get_clip_tracks` give the transcript, length and edit. On 27 Dec 2026 OpusClip was connected to every channel above except tt:striver.football, ig:striver_app,
ig:striver.football, ig:striver.brasil, yt:strivertv and both of Eleanor's. For posts with no OpusClip match, judge the caption and what is visible on the post, and mark the edit as unknown.
