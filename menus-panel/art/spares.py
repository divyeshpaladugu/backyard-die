# days to max the three stickers you bring, when the Shop shows all of them, 3 random, or 1 you bring + 2 random. python3 spares.py
import random,statistics as st
NEED=[0,0,5,10,20,40,60,90,120];COST=[0,0,100,200,300,500,800,1200,1900]
DC=[50,0,75,0,100,0,200];DK=[0,10,0,0,0,15,0];DG=[0,0,0,10,0,0,15]
ALL=list(range(10));UN=[0,0,0,0,1,3,6,10,15,21]
def run(mode,who,r,mpd=5):
    paid=who=='pays';look=.5 if who=='half on looks' else 0
    B=[0,1,2];lv=[1]*10;have=[0]*10;c=0.;m=0;last=[];sat=0;miss=0;day=0
    need=lambda i:sum(NEED[lv[i]+1:])-have[i]
    while any(lv[i]<8 for i in B) and day<400:
        day+=1;own=[i for i in ALL if m>=UN[i]];live=[i for i in B if need(i)>0]
        def give(n):
            if live:have[max(live,key=need)]+=n
        inc=0
        for _ in range(mpd):
            m+=1;w=r.random()<.5;inc+=120 if w else 80;own=[i for i in ALL if m>=UN[i]]
            for i in B:have[i]+=2 if w else 1
            for _ in range(4 if w else 2):have[r.choice(own)]+=1
        d=(day-1)%7;inc+=DC[d];give(DK[d]);g=DG[d]+(15 if d==6 else 0)
        if day<=42:inc+=3000/42;give(60/42);g+=50/42
        if paid and day<=42:inc+=6000/42;give(120/42);g+=300/42
        if paid:inc+=g*20+500*20/7  # turns its dice into Coins and buys about $5 a week
        c+=inc*(1-look)
        pool=[i for i in own if sum(NEED[lv[i]+1:])-have[i]>0]
        if mode=='all':show=pool
        else:
            show=[];fresh=[i for i in pool if i not in last] 
            if mode=='1+2':
                q=[i for i in B if i in pool];f=[i for i in q if i not in last] or q
                if f:show=[r.choice(f)]
            rest=[i for i in fresh if i not in show];r.shuffle(rest);show+=rest[:3-len(show)]
            rest=[i for i in pool if i not in show];r.shuffle(rest);show+=rest[:3-len(show)]
        last=show;cap=10;hit=0
        up=lambda:[(lv.__setitem__(i,lv[i]+1),have.__setitem__(i,have[i]-NEED[lv[i]])) for i in ()]
        def level():
            nonlocal c
            go=True
            while go:
                go=False
                for i in sorted(B,key=lambda i:lv[i]):
                    if lv[i]<8 and have[i]>=NEED[lv[i]+1] and c>=COST[lv[i]+1]:c-=COST[lv[i]+1];have[i]-=NEED[lv[i]+1];lv[i]+=1;go=True
        level()
        q=[i for i in show if i in B and need(i)>0]
        if any(need(i)>0 for i in B) :
            sat+=1;miss+=not q
        # keeps enough for the next level it already has spares for
        while cap and q and c>=20:
            i=max(q,key=need);have[i]+=1;c-=20;cap-=1;q=[i for i in q if need(i)>0]
        level()
    return day,miss/max(1,sat)
if __name__=='__main__':
    for who in('pays','free','half on looks'):
        print(who,end=': ')
        for mode in('all','3 random','1+2'):
            r=random.Random(3);x=[run(mode,who,r) for _ in range(1500)];d=sorted(a for a,_ in x);print(f'{mode} {st.mean(d):.1f} days (slowest tenth {d[int(len(d)*.9)]}), nothing useful on {100*st.mean(b for _,b in x):.0f}% of days',end=' | ')
        print()
