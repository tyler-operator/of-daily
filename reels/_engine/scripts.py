PNL=dict(topic='pnl',hero='the stopwatch',word='FLOOR',body=[
"So go stand at one station. Bring a stopwatch. Say one cycle takes 21 and a half minutes. Time every step. A minute and a half adds value. The other twenty is jams, waiting and moving things around.",
"Over a full shift, that's 33 minutes of real work. You paid for eight hours.",
"So where does the money hide? Look at the two worst steps. Six minutes clearing a jam. Five minutes waiting for a forklift. Get ten of those back. 22 cycles a shift. 250 days. $35 an hour. That's $32,000 a year, from one station. Across eight stations, it's $256,000.",
"The P&L is a bathroom scale. It gives you the number. It doesn't tell you what you ate. Most of us chase the loudest problem. Start with the most expensive one.",
"We did this on our own floor. Machines were stopped 10% of the time. We got that to 1.1%. Waste went from 22% to under 5%. Here's my read. You don't need software to start. You need four hours and a stopwatch.",
"The P&L tells you where to look. The shop floor tells you what to change. Comment FLOOR and we'll send you the real numbers."])
LOAD=dict(topic='load',hero='the truck',word='DOCK',body=[
"Here's how. A truck backs into your dock and waits 20 minutes before loading starts. Three loads a day. Ten trucks. That's ten hours, every day.",
"Ten hours is one driver's whole shift. It's like paying for a truck that never leaves the yard. At $35 an hour, that's $87,500 a year in wages alone.",
"So why doesn't anyone see it? Because there's no line on the P&L called waiting. It sits inside driver wages, and every truck looks busy.",
"So go stand at the dock. Write down three times. Truck in. Loading starts. Truck out. Now look at what fills the gap. Someone finds the paperwork. Someone pulls the order. Someone looks for a forklift. None of that needs the truck there.",
"It's a restaurant that starts chopping onions after you sit down. You could buy another truck. Or you could have the next load ready before this one gets back.",
"We did this in our own fleet. We found $129,000 a year. The fix cost $34,000 a year. Here's my read. Your drivers already know. Ask them first.",
"The load should wait for the truck. Never the other way round. Comment DOCK and we'll send you the playbook."])
ROBO=dict(topic='robo',hero='the robot arm',word='ROBOT',body=[
"Picture one robot cell, installed. $285,000. The arm is $71,000 of that. So who gets the rest?",
"Some goes to the fixture that holds the part. The tool that grabs it. The fence around it. But the biggest piece isn't a thing at all. It's hours. $111,000 of people drawing, programming, installing and testing.",
"Here's the catch. An integrator gets paid for about half the engineering hours it carries. Quotes that don't win. Jobs that run long. Nobody gets an invoice for those.",
"It's a tailor who measures everyone who walks in, and only some of them buy the suit.",
"Now look at what changes it. Sell a standard cell, and you stop drawing from a blank page. Program it offline, and a part takes three days, not four and a half. Then service what you built. At 4% a year, that one cell pays another $79,800 over seven years.",
"Here's my read. 11 in 12 Canadian factories don't own a robot yet. I don't think the shop that wins them has the best arm. I think it wastes the fewest hours.",
"The robot gets the attention. The hours are where the money is. Comment ROBOT and we'll send you the full report."])
R={}
def add(n,slug,base,v,kind,hook,theme,swap=None):
    b=list(base['body'])
    if swap:b[0]=b[0].replace(*swap)
    R[f'r{n:03d}-{slug}-{v}']=dict(topic=base['topic'],hero=base['hero'],word=base['word'],variant=v,hook_type=kind,theme=theme,beats=[hook]+b)
add(5,'answers-in-the-pnl',PNL,'a','contrast',"Your P&L says you had a bad month. It can't tell you which machine did it.",'dark')
add(5,'answers-in-the-pnl',PNL,'b','mistake',"We all fix the loudest problem first. It might not be the one costing you the most.",'light')
add(5,'answers-in-the-pnl',PNL,'c','number',"$256,000 a year. Hiding in the ten minutes between steps.",'green')
add(6,'the-next-load',LOAD,'a','contrast',"You run ten trucks. One of them is parked all day. And nobody in the building has noticed.",'dark')
add(6,'the-next-load',LOAD,'b','mistake',"Before you buy another truck, go stand at your loading dock for an hour.",'light',("Here's how.","Here's why."))
add(6,'the-next-load',LOAD,'c','number',"$87,500 a year. That's what a 20 minute wait can cost a ten-truck fleet.",'green')
add(7,'robot-integration',ROBO,'a','contrast',"Everyone looks at the robot. It's a quarter of the bill.",'dark')
add(7,'robot-integration',ROBO,'b','question',"What does a factory robot really cost? The robot is the small part of the answer.",'light')
add(7,'robot-integration',ROBO,'c','number',"$71,000 for the robot. $285,000 for the bill.",'green')
def words(r,per=.335):
    o=[];t=.35
    for i,b in enumerate(r['beats']):
        for w in b.split():
            d=per*(1.55 if w[-1] in '.?!' else 1.2 if w[-1]==',' else 1)*(1.5 if any(ch.isdigit() for ch in w) and len(w)>3 else 1)
            o.append([w,round(t,3),round(t+d*.86,3),i]);t+=d
    return o,t+1.2
if __name__=='__main__':
    for k,r in R.items():
        w,t=words(r);print(k,len(w),'words',round(t,1),'s')
    assert 2+3.5+6+1.5+2+5+1.5==21.5
    print(22*1.5,22*21.5/60,10*22/60*250*35,10*22/60*250*35*8, 285000*.25,285000*.39,285000*.04*7)

# 2026-12-18: P&L script v2, Ty's edit, approved
_b=[x.strip() for x in """Your P&L says you had a good month. It isn't telling you one machine costs you $32,000 a year.
The P&L is a bathroom scale. It gives you the number. It doesn't tell you what you ate. There's profit hiding in there that finance can't see.
So go stand at one station for a day. Bring a stopwatch. Time every step.
Here's the math. Say one cycle takes 21 minutes. Seven minutes adds value. The other 14 is jams, waiting and moving things around.
You pay for eight hours. Take out an hour for breaks. That's seven hours on the floor, and 20 cycles. Two hours and 20 minutes of it is real work.
Seems obvious. But most days we ask one question. Did the order get out today? It did. So nobody looks.
Here's the profit that question misses. Take the two worst steps. Six minutes clearing a jam. Five minutes waiting for a forklift. That's 11 minutes, 20 times a day. At $35 an hour, it's $32,000 a year. From one station. Across eight stations, it's $256,000.
We did this on our own floor. Machines were stopped 10% of the time. We got that to 1.1%.
Here's my read. You don't need software to start. You need one day and a stopwatch. The P&L gives you the number. The shop floor tells you what you ate.
Comment FLOOR and we'll send you the real numbers.""".split('\n')]
R['r005-answers-in-the-pnl-a'].update(topic='pnl2',beats=_b,hook_type='contrast')
