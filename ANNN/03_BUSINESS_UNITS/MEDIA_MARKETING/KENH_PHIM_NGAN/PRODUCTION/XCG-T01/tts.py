import json, asyncio, edge_tts, os, sys
V={"NAR":("vi-VN-NamMinhNeural","+0%","+0Hz"),"MOM":("vi-VN-HoaiMyNeural","+0%","+0Hz"),"NU":("vi-VN-HoaiMyNeural","+8%","+45Hz"),
"DAD":("vi-VN-NamMinhNeural","+5%","+8Hz"),"HM":("vi-VN-NamMinhNeural","-6%","-25Hz"),"BG":("vi-VN-NamMinhNeural","+18%","+30Hz"),
"B4":("vi-VN-HoaiMyNeural","-8%","-30Hz"),"TEA":("vi-VN-HoaiMyNeural","-2%","+12Hz"),"GUA":("vi-VN-NamMinhNeural","+4%","-12Hz"),
"PAR":("vi-VN-NamMinhNeural","+10%","+0Hz"),"QTD":("vi-VN-NamMinhNeural","-5%","-15Hz")}
d=os.path.dirname(os.path.abspath(__file__)); L=json.load(open(os.path.join(d,"lines.json"),encoding="utf-8"))
os.makedirs(os.path.join(d,"audio"),exist_ok=True)
async def main():
    for i,(s,c,t) in enumerate(L):
        v,r,p=V[c]; out=os.path.join(d,"audio",f"{i:02d}_{s}_{c}.mp3")
        if os.path.exists(out) and os.path.getsize(out)>1000: continue
        for k in range(6):
            try:
                await edge_tts.Communicate(t,v,rate=r,pitch=p).save(out); print("ok",out,flush=True); break
            except Exception as e:
                print("retry",k,type(e).__name__,flush=True)
                if os.path.exists(out): os.remove(out)
                await asyncio.sleep(3+k*3)
        await asyncio.sleep(1.2)
asyncio.run(main())
