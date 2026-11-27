const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [n,w,h] of [['d',1280,900],['m',390,844]]){const p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file:///mnt/user-data/outputs/shun/website-mockup/'+process.argv[2]+'.html');await p.waitForTimeout(800);await p.screenshot({path:`${process.argv[2]}_${n}.png`,fullPage:true});}
await b.close()})();
