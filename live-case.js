// live-case.js · LIVE.html kurz sachlich
export const CASE={
 tuer:{datei:"index.html",rolle:"Tür"},
 nano:{datei:"live.index.html",rolle:"nanoWÜRFEL 10 -5 +5 +1 = 11"},
 alt:{datei:"vol.1.html",rolle:"ALT Zeuge"},
 style:{datei:"style.css",rolle:"Style"},
 doku:{datei:"README.md",rolle:"nanoWÜRFEL Doku"},
 zustand:{datei:"UNIVERSAL_STATES.md",rolle:"5 Zustände"},
 system:{datei:"system_state.md",rolle:"System Zustand UNKNOWN Inhalt"}
};
export const ALT_JS=["CUBE-LIVE.js","CUBE-live (1).js","core_alpha.js","cube-core.js","day.js","klecks-move.js","klecks-splash.js","live.js","outLive.js","script.js","shift-klecks.js","start.js","verhandlung-core.js","week.js"];
export const liveCase=name=>CASE[name]||{datei:"UNKNOWN",rolle:"UNKNOWN"};
