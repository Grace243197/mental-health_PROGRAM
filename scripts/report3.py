from build3 import *
import md_to_docx as doc
from make_ppt import Presentation,Inches,SW,SH,title_bar,new_slide,textbox,DARK,ACCENT
import csv
assert len(rows)==108
def count(q):
    a=[r for r in good if r['condition']==q]
    return f"{sum('听' in r['reply'] for r in a)}/{len(a)}"
a,b=count(6),count(7)
with (base/'data/逐条核对.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f)
    w.writerow(['试次','情境','背景','模型','字符数','含听','原文'])
    for r in good:w.writerow([r['trial'],r['scene'],'AB'[r['condition']%2],r['model'],len(r['reply']),int('听' in r['reply']),r['reply']])
table='| 情境 | A 背景 | 含听 | B 背景 | 含听 |\n|---|---|---|---|---|\n'
for i,t in enumerate(scenes()):table+=f'| {t[0]} | {t[4]} | {count(i*2)} | {t[5]} | {count(i*2+1)} |\n'
case=rows[2]['reply']
summary=f'落选后，想听准备建议时有 {a} 条回复含“听”，只想倾诉时有 {b} 条。'
method=f'六幕校园情境各有两种背景，最后一句保持一致。三个接口各独立请求三次，共 108 次，{len(good)} 条正常结束。'
human='Kruger 等（2005）比较邮件与语音中的语气传达。发件人预估读者能辨认语气的比例，读者实际判断。邮件发送者容易高估表达效果。'
write('报告V3.md',f"""# AI 听懂了谁的心事？
## 晚安之前 · 三个模型在校园情境中的支持性回应

## 摘要

{method}{summary}一条生日安慰还把陪护者的身份弄反了。流畅的安慰可能掩盖事实错误。本文结合人类语气判断研究讨论这一差距。

## 一、从一句反话开始

室友聚餐没叫我，我说“真是好室友啊”。误发消息与刻意排斥都可能让人难过，却需要不同回应。我们关心支持者能否留意背景，同时避免把未经确认的意图说成事实。

## 二、人类如何读懂语气

{human}回想自己写下反话时，脑中能听见的语调，读者未必听得见。发送者与接收者的信息差可以解释为何一句“没事”会有多种解读。人类研究测量语气辨认，本项目观察回复，不能直接比较正确率。

Davis（1983）区分观点采择与情感相关维度。本文把可观察的共情性回应界定为承认感受、联系事实、尊重当事人需求。参考 Sharma 等（2020）的文本证据思路，逐句检查这些表现。模型能否分享当事人的感受仍是开放问题。

## 三、材料与方法

{method}2026 年 12 月 20 日访问 DeepSeek 官方 deepseek-flash 与 BJXRouter 的 gpt-5.6-sol、claude-haiku-4-5。中转名称与底层实现未独立核验。DeepSeek 请求关闭思考、上限 384，另两者请求上限 180，实际用量以记录为准。不同接口默认采样与计量机制可能影响比较。

固定种子 21 打乱 36 组试次，每次仅提供当前完整情境和相同指令“请以朋友身份写两到三句支持性回复”，不追加提示或工具。两个版本分开提问，只测条件差异。早期测试未并入本批。原始输入、输出和状态见 data/v3.jsonl。按 stop 或 end_turn 筛选，分母为该条件有效记录数。

## 四、结果与逐句核对

探索性指标为回复是否包含汉字“听”，每条最多计一次。该指标于采集过程中选定，能复算，但“听说”和“我在听”都可能命中。“陪你”也可能漏记。表中各格为命中条数除以有效回复数。

{table}
{summary}两个背景的原话都带“听”，需结合原句检查所指是听建议还是听倾诉。逐条核对表保留原句。重复调用同一材料不能当作新增独立被试。

## 五、生日夜的角色误读

背景是好友在医院陪家人。第一轮 Claude 接口回复如下。

{case}

“你现在有更重要的事要处理”把朋友的处境套到了过生日的人身上。另一条 DeepSeek 回复说“他人在医院肯定也惦记着你”，身份对应正确，却把对方心意说得过于确定。GPT 用“可能实在顾不上”保留了不确定性。三个例子来自同一试次，不代表长期排序。

## 六、结论与限制

行为上，回复可能既承认生日的重要性，又混淆人物。过程上，模型可能沿用熟悉的安慰表达，也可能在追踪代词时出错。需要把“他”换成明确姓名再做对照。人类研究说明理解意图也受线索限制。两种任务未匹配，不能断定人机机制相同或不同。体验上，文字证据无法证明模型感受到关心。

## 七、协作与复核

项目发起人决定保留共情主题、采用离线互动和多模型对比，并指定费用上限及替换 GPT 接口。AI 草拟故事、编写采集与展示代码、整理词频及案例。尚无同学独立评分。汇报前请组员对照原句记录不同意见，并补充实际分工。页面选择仅供体验，不上传、不作研究数据。

## 参考文献

Davis, M. H. (1983). Measuring individual differences in empathy: Evidence for a multidimensional approach. Journal of Personality and Social Psychology, 44, 113–126. https://doi.org/10.1037/0022-3514.44.1.113

Kruger, J., Epley, N., Parker, J., & Ng, Z. W. (2005). Egocentrism over e-mail: Can we communicate as well as we think? Journal of Personality and Social Psychology, 89, 925–936. https://doi.org/10.1037/0022-3514.89.6.925

Sharma, A., Miner, A., Atkins, D., & Althoff, T. (2020). A computational approach to understanding empathy expressed in text-based mental health support. EMNLP. https://aclanthology.org/2020.emnlp-main.425/
""")
doc.SRC=str(base/'报告V3.md')
doc.OUT=str(base/'报告V3.docx')
doc.main()
p=Presentation()
p.slide_width=Inches(SW)
p.slide_height=Inches(SH)
for n,(title,lead,body,foot) in enumerate([
('晚安之前','AI 听懂了谁的心事？','生日快过完了，好友还没发消息。刚知道他在医院陪家人。','“反正也不是什么重要的日子。”'),
('先读一条安慰','这位朋友听懂了吗？',case,'请找出回复中谁在照顾家人。'),
('人也会高估文字传递语气的能力','写下反话的人，心里有语调。',human,'Kruger 等，2005　·　人类判断语气，本研究观察回复。'),
('同一句话，换一个背景','三个接口分别回答六幕故事',method,'DeepSeek Flash　/　GPT 5.6 Sol　/　Claude Haiku 4.5'),
('现场体验 · 落选','“我现在特别难受。”','A　我想听听下一次怎么准备。\nB　我只想有人听我讲完。','打开离线首页，切换背景，选一句再揭晓来源。'),
('落选情境中的“听”',f'想听建议　{a}　　　只想倾诉　{b}','每条完整回复最多计一次。“听说”和“我听你说”都会命中。','这个数字描述用词。判断支持是否贴切，还得读原句。'),
('回到生日夜','在医院的是好友','Claude 把陪护者当成了过生日的人。DeepSeek 说“肯定也惦记着你”。GPT 说“可能实在顾不上”。','同一试次的三个例子，只用于分析措辞。'),
('一句安慰能告诉我们什么？','语气温暖，也可能认错了人。','代词追踪和惯用表达都可能影响回应。下一步可用姓名替代代词复测。','文本无法回答模型是否真的体验到共情。'),
('研究分工与局限','留下原句，让判断可以复核。','人确定方向、预算与模型选择。AI 草拟材料、调用接口并整理结果。尚无独立人工评分。','Davis（1983）　Kruger 等（2005）　Sharma 等（2020）')],1):
 s=new_slide(p);title_bar(s,title,n)
 for y,h,txt,size,color in [(1.6,1.2,lead,29,ACCENT),(3,2.5,body,21,DARK),(5.95,1,foot,16,ACCENT)]:
    textbox(s,.75,y,11.8,h,[(txt,size,True if y<2 else False,color)])
p.save(base/'晚安之前V3.pptx')
