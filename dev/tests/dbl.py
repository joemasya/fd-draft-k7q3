import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from base import *
# Двойное касание: второе через 170 мс не должно ничего сделать на экране, который открыло первое
SN="()=>JSON.stringify([S&&S.stage,S&&S.log.length,S&&S.rounds,S&&S.coachLog.length,S&&S.captain,S&&S.boxes.filter(b=>b.open).length,S&&S.bonus.filter(x=>x!==null).length,S&&!!S.sim8,sheet&&sheet.type,LB.records.length,S&&S.sim8&&JSON.stringify(S.sim8.matches.map(m=>[m.gh,m.ga]))])"
OPEN="()=>{act('start',{});S.rounds=6;for(var i=0;i<18;i++)S.flipped[i]=true;render()}"
SIM="()=>{act('jump',{v:'sim'});act('simRun',{});act('simEnd',{})}"
CO="()=>{act('jump',{v:'coach'});S.coachPack.forEach((c,i)=>S.coachFlip[i]=true);S.coachLog=[];if(%s)S.names.forEach((_,t)=>S.coachLog.push([S.coachPack[t],t]));render()}"
CASES=[(n,OPEN,'.card.up[data-a=pick]>>nth=%d'%i) for i,n in ((0,'карточка 1'),(4,'карточка 5'),(7,'карточка 8'))]+[
 ('раунд',"()=>act('start',{})",'[data-a=nextRound]'),('отмена покупки',"()=>{act('start',{});for(let i=0;i<4;i++)S.log.push([S.deck.findIndex((c,q)=>takenBy(q)<0&&!canTake(i%S.n,q)),i%S.n,1]);S.rounds=9;render()}",'[data-a=undo]'),
 ('тренер',CO%'0','[data-a=coachPick]>>nth=0'),('отмена тренера',CO%'1','[data-a=undoCoach]'),('к капитанам',CO%'1','[data-a=toCaptain]'),
 ('к боксам',"()=>{act('jump',{v:'boxes'});S.stage='captain';render()}",'[data-a=toBoxes]'),('к +1',"()=>{act('jump',{v:'bonus'});S.stage='boxes';render()}",'[data-a=toBonus]'),
 ('пересыграть',SIM,'[data-a=simAgainAsk]'),('удалить запись',SIM.replace("act('simEnd',{})","act('simEnd',{});act('lbToggle',{})"),'[data-a=lbDelAsk]>>nth=0'),('начать заново',"()=>{act('jump',{v:'boost'});act('resetAsk',{})}",'[data-a=resetDo]')]
bad=[]
with sync_playwright() as p:
    b=getattr(p,__import__('os').environ.get('FD_ENGINE','webkit')).launch()
    for w,h in ((390,844),(320,568)):
        c,pg,log=mk(b,w,h,True)
        for nm,pre,sel in CASES:
            pg.evaluate("()=>{fxEnd();S=null;sheet=null;view='game';LB.records=[];LB.players=[];setup.n=4;simAsk=false;lbAsk=null;render()}"); pg.evaluate(pre); pg.wait_for_timeout(100)
            e=pg.query_selector(sel)
            if not e: bad.append(nm+': нет кнопки'); continue
            e.scroll_into_view_if_needed(); pg.wait_for_timeout(60); q=e.bounding_box(); x,y=q['x']+q['width']/2,q['y']+q['height']/2; pg.evaluate("clickLock=0")
            s0=pg.evaluate(SN); pg.touchscreen.tap(x,y); pg.wait_for_timeout(40); s1=pg.evaluate(SN); pg.wait_for_timeout(130); pg.touchscreen.tap(x,y); pg.wait_for_timeout(60); s2=pg.evaluate(SN)
            if s1==s0 and sel.find('Ask')<0: bad.append('%d %s: первое касание не сработало'%(w,nm))
            if s2!=s1: bad.append('%d %s: %s -> %s'%(w,nm,s1[:120],s2[:120]))
        if log['err']: bad.append(str(log['err'][:2]))
        c.close()
    b.close()
print('двойные касания везде:','ПЛОХО '+'; '.join(bad) if bad else 'всё ок')
