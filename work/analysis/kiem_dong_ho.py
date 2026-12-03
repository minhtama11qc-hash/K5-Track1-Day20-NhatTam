"""Kiểm luật xem hết bằng đồng hồ: phần đã phát (bỏ trùng) so với thời gian từ mốc đầu tới mốc cuối mỗi lần mở.
Ước lượng rộng tay, nên số cặp bất thường là mức tối thiểu. Chạy ở gốc repo."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
from chang2 import *
raw=load();d=filt(raw,keep_ids(raw),START);p=pairs(d)
e=d['ev'][d['ev'].video.isin(p.video)].sort_values(['ma_hv','video','t'],kind='stable')
# dong ho: tong (moc dau->cuoi) trong tung lan mo; khoang lang qua 10 phut van tinh => uoc luong rong tay
e['lan']=e.groupby(['ma_hv','video']).su_kien.transform(lambda s:(s=='video_opened').cumsum())
w=e.groupby(['ma_hv','video','lan']).t.agg(lambda t:(t.max()-t.min()).total_seconds()).groupby(level=[0,1]).sum().rename('dh').reset_index()
q=p.merge(w,on=['ma_hv','video']);pos=q[q.phat>0]
for lb,x in (('co doan',pos),('>=80%',pos[pos.pct>=.8])):
    print(lb,len(x),{k:int((x.phat>k*x.dh+5).sum()) for k in (1,1.25,1.5,2,3)})
hit=pos[pos.pct>=.8]
bad=hit[hit.phat>2*hit.dh+5];print('nguoi trong bad',bad.ma_hv.nunique(),'top',bad.ma_hv.value_counts().head(6).to_dict(),'ended',bad.ended.mean())
for k in (1.25,1.5,2,2.5):
    ok=hit[hit.phat<=k*hit.dh+5];print('k',k,'cap',len(ok),round(len(ok)/len(p)*100,1),'nguoi',ok.ma_hv.nunique(),round(ok.ma_hv.nunique()/583*100,1))
print('toc do',d['play'].toc_do_phat.value_counts().to_dict())
z=q[q.phat==0];print('zero pairs open count',(z.n_open==1).sum(),'dh<30s',(z.dh<30).sum(),'ppl',z.ma_hv.nunique(),'nguoi chi zero',len(set(z.ma_hv)-set(pos.ma_hv)))
