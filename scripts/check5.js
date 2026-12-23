const click5=s=>{let b=[...app.querySelectorAll('button')].find(x=>x.textContent.includes(s));if(!b)throw Error(s+app.innerText.slice(-50));b.click()}
try{
for(let n=0;n<2;n++)for(let i=0;i<3;i++){
 test(n);click5(checks[n][1][i]);if(!app.innerText.includes(notes[n][i]))throw Error('missing feedback')
 nav.click();nav.click();if(!app.innerText.includes(notes[n][i]))throw Error('lost feedback')
}
go(home)

for(let short of [false,true]){
 click5(short?'课堂速玩':'开始六幕')
 if(!short){click5('慢慢说');click5('进入第一幕')}
 for(let i=0;i<(short?1:6);i++){
 click5('选这条');click5(reasons[0]);click5('部分合适')
 click5(skills[current().i][3]);if(app.innerText.includes(skills[current().i][5]))throw Error('spoiler');click5('换我')
 if(i%2)click5('只看示范')
 else{let t=app.querySelector('textarea');t.value='我在听，别想太多';t.oninput();nav.click();nav.click();click5('看看怎么改');if(!app.innerText.includes('这句可以换成'))throw Error('feedback')}
 click5(short?'本幕回顾':i===5?'离场练习':'下一幕')
 }
 if(!short){click5('我在，你');click5('查看个人手册')}
 if(!app.innerText.includes('下载文字手册')||historyList.length!==(short?1:6))throw Error('report')
 if(app.querySelectorAll('details').length!==historyList.length)throw Error('counts');click5('回首页')
}
if(rows.some(r=>/你可以这样回|更直白地表达，可以试试/.test(line(r))))throw Error('excerpt')
click5('课堂速玩');click5('选这条');click5('跳过理由');click5('部分合适');click5(skills[3][3]);click5('换我')
app.querySelector('textarea').value='123';click5('看看怎么改')
if(!app.innerText.includes('还没读到'))throw Error('digits')
click5('跳过练习');if(!app.innerText.includes('练习已跳过')||app.innerText.includes('undefined'))throw Error('skip')
document.title='PASS-V5'
}catch(e){document.title=String(e)}
