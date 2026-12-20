const click=(s,i=0)=>[...app.querySelectorAll('button')].filter(b=>b.textContent.includes(s))[i].click()
function check(v){if(!v)throw Error('check failed')}
click('开始体验')
for(let i=0;i<6;i++){
 check(current().i===(i+3)%6)
 click('选这条',i%3)
 nav.click()
 click(scenes[i][0])
 check(app.querySelectorAll('details').length===6)
 nav.click()
 click(reasons[i%5])
 check(app.querySelectorAll('article').length===2)
 click(ratings[i%4])
}
check(app.querySelectorAll('details').length===6)
check(app.querySelectorAll('progress').length===12)
click('再体验')
check(!historyList.length)
document.title='PASS-V4'
