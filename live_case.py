# live_case.py
CASE={"tuer":"index.html","nano":"live.index.html","alt":"vol.1.html","style":"style.css","doku":"README.md","zustand":"UNIVERSAL_STATES.md","system":"system_state.md"}
ALT_JS=["CUBE-LIVE.js","CUBE-live (1).js","core_alpha.js","cube-core.js","day.js","klecks-move.js","klecks-splash.js","live.js","outLive.js","script.js","shift-klecks.js","start.js","verhandlung-core.js","week.js"]
def live_case(name): return CASE.get(name,"UNKNOWN")
if __name__=="__main__":
 for k,v in CASE.items(): print(k,v)
 print("ALT_JS",len(ALT_JS),"Inhalt UNKNOWN")
