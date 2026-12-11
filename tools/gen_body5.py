exec(open('tools/gen_body.py').read().split("b3=open")[0])  # reuse cr(), M, body outline points

def P(pts,closed=True): return cr(pts,closed)
def mir(pts): return [(360-x,y) for x,y in pts]

# ---------- improved silhouette pieces ----------
half=[(205,130),(207,150),(220,166),(262,173),(298,186),(310,206),(304,236),(290,262),(284,300),(277,340),(268,378),(272,410),(282,452),(284,490),(280,560),(268,640),(256,712),(262,760),(260,820),(244,880),(234,922),(242,960),(250,984),(236,998),(206,998),(197,984),(198,930),(196,880),(192,800),(196,730),(192,650),(186,560),(181,506)]
torso=P(half+mir(half)[::-1])
arm=[(298,186),(324,192),(340,214),(344,250),(346,300),(344,350),(343,384),(351,420),(349,458),(338,498),(342,512),(348,540),(347,566),(340,590),(330,600),(320,598),(312,586),(306,566),(304,540),(308,512),(313,498),(314,460),(310,420),(304,386),(298,350),(292,300),(288,262),(292,232)]
armR=P(arm); armL=P(mir(arm))
head=[(180,2),(207,8),(223,30),(227,58),(223,84),(215,104),(201,120),(180,129),(159,120),(145,104),(137,84),(133,58),(137,30),(153,8)]
headP=P(head)

def O(pts): return P(pts)
# ---------- organs (figure coordinates) ----------
lungR=O([(160,182),(136,192),(114,218),(100,256),(94,300),(96,336),(122,332),(150,336),(170,332),(174,300),(172,250),(170,206)])
lungL=O([(200,182),(224,192),(246,218),(260,256),(266,300),(264,336),(240,334),(226,332),(234,312),(226,290),(210,276),(196,262),(192,220)])
heart=O([(186,252),(206,244),(228,252),(244,272),(246,298),(236,318),(216,326),(196,320),(178,306),(170,286),(172,266)])
liver=O([(90,324),(120,314),(160,316),(200,320),(240,322),(256,328),(246,338),(214,344),(180,356),(150,372),(120,380),(98,374),(88,352)])
stom=O([(214,326),(240,318),(262,326),(272,346),(268,370),(252,388),(228,392),(206,386),(196,372),(210,366),(228,366),(238,352),(228,338)])
spleen=O([(268,330),(282,340),(286,362),(278,378),(266,372),(266,352)])
gb=O([(148,362),(158,360),(164,372),(158,384),(148,380)])
kidR=O([(104,360),(120,352),(132,364),(128,378),(132,392),(122,404),(106,398),(100,380)])
kidL=O([(256,354),(240,346),(228,358),(232,372),(228,386),(238,398),(254,392),(260,374)])
panc=O([(168,366),(200,360),(236,358),(250,364),(240,370),(204,372),(172,376)])
bladder=O([(160,458),(170,446),(190,446),(200,458),(200,476),(190,488),(170,488),(160,476)])
colon_path=P([(118,478),(114,440),(116,410),(132,398),(180,402),(228,398),(248,408),(252,440),(250,470),(238,490),(212,500),(190,506)],closed=False)
simass=O([(134,404),(180,400),(230,404),(246,428),(242,458),(216,476),(180,482),(146,476),(122,456),(122,428)])
coil=['M140 418 Q160 408 178 418 Q196 428 214 416 Q230 408 236 424','M130 438 Q148 428 166 440 Q184 452 202 438 Q222 426 240 442','M134 458 Q152 448 170 460 Q188 470 206 458 Q224 448 236 460','M150 474 Q166 466 180 474','M158 410 Q150 426 160 436','M206 428 Q214 444 204 452']
si='<path d="'+simass+'" fill="#eaa999" filter="url(#vol)"/>'+''.join(f'<path d="{c}" stroke="#b86d5d" stroke-width="2" fill="none" opacity=".75"/><path d="{c}" stroke="#fde1d8" stroke-width="2" fill="none" opacity=".5" transform="translate(0 -3)"/>' for c in coil)

defs='''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
 <filter id="vol" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB">
  <feGaussianBlur in="SourceAlpha" stdDeviation="5" result="b"/>
  <feDiffuseLighting in="b" surfaceScale="6" diffuseConstant="1.15" lighting-color="#ffffff" result="d"><feDistantLight azimuth="235" elevation="55"/></feDiffuseLighting>
  <feComposite in="d" in2="SourceAlpha" operator="in" result="dd"/>
  <feBlend in="SourceGraphic" in2="dd" mode="multiply" result="sh"/>
  <feSpecularLighting in="b" surfaceScale="6" specularConstant=".55" specularExponent="22" lighting-color="#ffffff" result="s"><feDistantLight azimuth="235" elevation="48"/></feSpecularLighting>
  <feComposite in="s" in2="SourceAlpha" operator="in" result="ss"/>
  <feComposite in="sh" in2="ss" operator="arithmetic" k2="1" k3=".6"/>
 </filter>
 <filter id="volBig" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB">
  <feGaussianBlur in="SourceAlpha" stdDeviation="14" result="b"/>
  <feDiffuseLighting in="b" surfaceScale="16" diffuseConstant="1.28" lighting-color="#ffffff" result="d"><feDistantLight azimuth="230" elevation="46"/></feDiffuseLighting>
  <feGaussianBlur in="d" stdDeviation="2.5" result="d"/>
  <feComposite in="d" in2="SourceAlpha" operator="in" result="dd"/>
  <feBlend in="SourceGraphic" in2="dd" mode="multiply" result="sh"/>
  <feSpecularLighting in="b" surfaceScale="9" specularConstant=".3" specularExponent="14" lighting-color="#fff4ea" result="s"><feDistantLight azimuth="235" elevation="50"/></feSpecularLighting>
  <feComposite in="s" in2="SourceAlpha" operator="in" result="ss"/>
  <feComposite in="sh" in2="ss" operator="arithmetic" k2="1" k3=".45"/>
 </filter>
 <filter id="volHead" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB">
  <feGaussianBlur in="SourceAlpha" stdDeviation="12" result="b"/>
  <feDiffuseLighting in="b" surfaceScale="7" diffuseConstant="1.22" lighting-color="#ffffff" result="d"><feDistantLight azimuth="230" elevation="58"/></feDiffuseLighting>
  <feGaussianBlur in="d" stdDeviation="2" result="d"/>
  <feComposite in="d" in2="SourceAlpha" operator="in" result="dd"/>
  <feBlend in="SourceGraphic" in2="dd" mode="multiply" result="sh"/>
  <feSpecularLighting in="b" surfaceScale="7" specularConstant=".25" specularExponent="14" lighting-color="#fff4ea" result="s"><feDistantLight azimuth="230" elevation="50"/></feSpecularLighting>
  <feComposite in="s" in2="SourceAlpha" operator="in" result="ss"/>
  <feComposite in="sh" in2="ss" operator="arithmetic" k2="1" k3=".4"/>
 </filter>
 <filter id="tx" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency=".7" numOctaves="3" seed="7" result="n"/>
  <feColorMatrix in="n" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .22 0" result="na"/>
  <feComposite in="na" in2="SourceAlpha" operator="in" result="nm"/>
  <feBlend in="SourceGraphic" in2="nm" mode="soft-light"/>
 </filter>
 <filter id="sb4"><feGaussianBlur stdDeviation="4"/></filter>
 <filter id="sb8" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="8"/></filter>
 <filter id="sb2"><feGaussianBlur stdDeviation="1.6"/></filter>
 <linearGradient id="sk5" x1="0" x2="1"><stop offset="0" stop-color="#e9b896"/><stop offset=".5" stop-color="#f6d6bf"/><stop offset="1" stop-color="#e7b593"/></linearGradient>
 <linearGradient id="hair5" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#3a271c"/><stop offset="1" stop-color="#5a3c2b"/></linearGradient>
 <linearGradient id="colonG" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#f0c3a8"/><stop offset="1" stop-color="#d79b7e"/></linearGradient>
</defs></svg>
'''

organs=f'''
 <g opacity=".95">
  <!-- deep vessels -->
  <g fill="none" stroke-linecap="round">
   <path d="M204 262 Q208 236 200 230 Q190 226 192 250 L194 420 Q192 432 184 444 M194 420 Q198 432 206 444" stroke="#c63a31" stroke-width="7" opacity=".85"/>
   <path d="M176 262 L174 230 M172 300 L176 420" stroke="#4d62ad" stroke-width="7" opacity=".7"/>
   <path d="M196 236 Q228 222 252 232 M190 236 Q150 222 120 232" stroke="#c63a31" stroke-width="3.5" opacity=".8"/>
  </g>
  <!-- trachea -->
  <path d="M174 130 L186 130 L187 226 L173 226 Z" fill="#f1dcd4" filter="url(#vol)"/>
  <g stroke="#d5b3a9" stroke-width="1.5" opacity=".9"><path d="{' '.join(f'M174 {y} H186' for y in range(136,226,7))}"/></g>
  <path d="M174 222 Q160 236 150 246 M186 222 Q200 236 212 246" stroke="#e8cfc6" stroke-width="9" fill="none" stroke-linecap="round"/>
  <!-- lungs -->
  <g filter="url(#vol)"><path d="{lungR}" fill="#eaa6ab"/><path d="{lungL}" fill="#eaa6ab"/></g>
  <g filter="url(#tx)" opacity=".5"><path d="{lungR}" fill="#e49aa1"/><path d="{lungL}" fill="#e49aa1"/></g>
  <g stroke="#b7646d" stroke-width="1.6" fill="none" opacity=".55"><path d="M100 262 Q134 256 170 238"/><path d="M96 300 Q130 290 152 316"/><path d="M262 270 Q236 280 214 284"/></g>
  <!-- heart -->
  <path d="M206 256 Q204 222 220 214 Q238 208 244 226" stroke="#c63a31" stroke-width="13" fill="none" stroke-linecap="round" filter="url(#vol)"/>
  <path d="M186 258 Q184 236 188 214" stroke="#5368b4" stroke-width="12" fill="none" stroke-linecap="round" filter="url(#vol)"/>
  <path d="M214 262 Q206 246 196 240" stroke="#7684c4" stroke-width="11" fill="none" stroke-linecap="round" filter="url(#vol)"/>
  <path d="{heart}" fill="#d0473e" filter="url(#vol)"/>
  <path d="M198 252 Q222 284 216 324" stroke="#f3d394" stroke-width="5" fill="none" opacity=".85" filter="url(#sb2)"/>
  <path d="M198 252 Q222 284 216 324 M184 276 Q196 296 206 318" stroke="#9c1f1f" stroke-width="1.4" fill="none" opacity=".75"/>
  <!-- diaphragm -->
  <path d="M92 330 Q136 300 180 318 Q226 300 270 330" stroke="#b85a4c" stroke-width="5" fill="none" opacity=".55" filter="url(#sb2)"/>
  <!-- retroperitoneal: kidneys, pancreas -->
  <g opacity=".85"><path d="{kidR}" fill="#b85a47" filter="url(#vol)"/><path d="{kidL}" fill="#b85a47" filter="url(#vol)"/></g>
  <path d="{panc}" fill="#e6c27a" filter="url(#vol)" opacity=".8"/>
  <!-- liver, gallbladder, stomach, spleen -->
  <path d="{liver}" fill="#a8452f" filter="url(#vol)"/>
  <path d="{liver}" fill="#a8452f" filter="url(#tx)" opacity=".35"/>
  <path d="M190 320 Q182 342 170 364" stroke="#6a2416" stroke-width="1.6" fill="none" opacity=".6"/>
  <path d="{gb}" fill="#7da447" filter="url(#vol)"/>
  <path d="{stom}" fill="#eba897" filter="url(#vol)"/>
  <path d="M222 336 Q246 336 258 354 M214 356 Q236 356 248 374" stroke="#c87a68" stroke-width="1.6" fill="none" opacity=".6"/>
  <path d="{spleen}" fill="#8e4a74" filter="url(#vol)"/>
  <!-- colon -->
  <path d="{colon_path}" stroke="#d99d80" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round" filter="url(#vol)"/>
  <path d="{colon_path}" stroke="#b57458" stroke-width="22" fill="none" stroke-linecap="round" stroke-dasharray="1.5 10" opacity=".32"/>
  <!-- small intestine -->
  {si}
  <!-- bladder -->
  <path d="{bladder}" fill="#e6a99b" filter="url(#vol)"/>
 </g>'''

skeleton=('<g fill="none" stroke="#fbf6ee" stroke-linecap="round" opacity=".42" filter="url(#sb2)">'
 '<path d="M176 182 Q130 172 78 190 M184 182 Q230 172 282 190" stroke-width="7"/>'
 +''.join(f'<path d="M172 {y} Q{136-k*3} {y-6+k*2} {108-k*2} {y+22+k*4}" stroke-width="3.4"/><path d="M188 {y} Q{224+k*3} {y-6+k*2} {252+k*2} {y+22+k*4}" stroke-width="3.4"/>' for k,y in enumerate(range(204,330,18)))
 +'<path d="M174 196 L174 312 M186 196 L186 312" stroke-width="5"/>'
 '<path d="M96 424 Q96 396 124 410 Q150 430 164 484 M264 424 Q264 396 236 410 Q210 430 196 484 M162 500 Q180 492 198 500" stroke-width="9"/>'
 '<path d="M136 498 Q126 610 128 712 M224 498 Q234 610 232 712 M226 736 L222 910 M134 736 L138 910" stroke-width="9"/>'
 '<path d="M322 210 L326 380 M38 210 L34 380 M328 392 L332 496 M32 392 L28 496" stroke-width="6"/></g>'
 '<g fill="#fbf6ee" opacity=".45"><ellipse cx="226" cy="722" rx="11" ry="13"/><ellipse cx="134" cy="722" rx="11" ry="13"/></g>')

vessels=('<g fill="none" stroke-linecap="round" filter="url(#sb2)">'
 '<g stroke="#c8362f" stroke-width="2.6" opacity=".6"><path d="'+cr([(184,444),(168,470),(154,520),(146,620),(144,720),(146,820),(150,920)],False)+'"/><path d="'+cr([(206,444),(206,470),(214,520),(218,620),(216,720),(214,820),(210,920)],False)+'"/>'
 '<path d="'+cr([(252,232),(300,212),(322,260),(322,380),(330,460),(326,540)],False)+'"/><path d="'+cr([(108,232),(60,212),(38,260),(38,380),(30,460),(34,540)],False)+'"/></g>'
 '<g stroke="#3f58a8" stroke-width="2.4" opacity=".45"><path d="'+cr([(176,444),(160,470),(146,520),(138,620),(136,720),(138,820),(142,920)],False)+'"/><path d="'+cr([(196,444),(200,470),(222,520),(226,620),(224,720),(222,820),(218,920)],False)+'"/>'
 '<path d="'+cr([(248,240),(296,222),(314,262),(314,380),(320,460),(318,540)],False)+'"/><path d="'+cr([(112,240),(64,222),(46,262),(46,380),(40,460),(42,540)],False)+'"/></g></g>')

# soft muscular modelling (blurred shading, no outlines)
muscle=('<g filter="url(#sb4)" fill="none" stroke-linecap="round">'
 '<g stroke="#b77a58" opacity=".35" stroke-width="5">'
 '<path d="M186 262 Q220 284 262 270 Q282 258 288 236 M174 262 Q140 284 98 270 Q78 258 72 236"/>'      # pectoral lower edges
 '<path d="M180 200 L180 320"/>'
 '<path d="M206 330 Q214 400 204 470 M154 330 Q146 400 156 470"/>'                                      # rectus borders
 '<path d="M160 352 Q180 360 200 352 M162 388 Q180 394 198 388"/>'
 '<path d="M270 420 Q236 456 194 498 M90 420 Q124 456 166 498"/>'                                        # inguinal
 '<path d="M304 210 Q322 250 314 282 M56 210 Q38 250 46 282"/>'                                          # deltoid
 '<path d="M214 520 Q224 600 222 690 M146 520 Q136 600 138 690"/>'                                       # quads
 '<path d="M210 724 Q226 744 244 724 M150 724 Q134 744 116 724"/>'
 '<path d="M248 790 Q252 830 240 870 M112 790 Q108 830 120 870"/>'
 '<path d="M168 132 Q172 152 166 170 M192 132 Q188 152 194 170"/></g>'
 '<g stroke="#fff6ee" opacity=".35" stroke-width="7"><path d="M120 214 Q150 206 168 216 M240 214 Q210 206 192 216"/><path d="M232 560 Q240 620 236 680 M128 560 Q120 620 124 680"/></g></g>')

face=('<g>'
 '<g filter="url(#sb4)" opacity=".55"><ellipse cx="167" cy="66" rx="11" ry="6" fill="#c88c6b"/><ellipse cx="193" cy="66" rx="11" ry="6" fill="#c88c6b"/><path d="M180 70 L176 88 Q180 92 186 88" stroke="#c08061" stroke-width="5" fill="none"/><ellipse cx="180" cy="122" rx="22" ry="6" fill="#b37552"/></g>'
 '<path d="M157 55 Q167 50 177 54 M183 54 Q193 50 203 55" stroke="#5a3d2c" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".85"/>'
 '<path d="M160 66 Q167 61.5 174 66 Q167 69.5 160 66 Z M186 66 Q193 61.5 200 66 Q193 69.5 186 66 Z" fill="#fbf4ee"/>'
 '<circle cx="167" cy="65.6" r="2.6" fill="#4a3324"/><circle cx="193" cy="65.6" r="2.6" fill="#4a3324"/>'
 '<path d="M160 66 Q167 61.5 174 66 M186 66 Q193 61.5 200 66" stroke="#6b4a37" stroke-width="1" fill="none"/>'
 '<path d="M176 86 Q180 89 185 86" stroke="#a8694c" stroke-width="1.3" fill="none"/>'
 '<path d="M170 100 Q175 97.5 180 98.5 Q185 97.5 190 100 Q180 105 170 100 Z" fill="#c4806f"/>'
 '<path d="M170 100 Q180 102 190 100" stroke="#9a5a4a" stroke-width=".8" fill="none"/></g>')
hair=P([(134,54),(137,26),(156,6),(180,0),(205,6),(223,24),(228,52),(222,40),(212,30),(196,24),(180,22),(162,24),(148,32),(139,42)])
ears=f'<path d="{cr([(224,60),(229,58),(231,70),(228,84),(222,86)],False)}" fill="#e3a885" filter="url(#vol)"/><path d="{cr(mir([(224,60),(229,58),(231,70),(228,84),(222,86)]),False)}" fill="#e3a885" filter="url(#vol)"/>'
fingers=('<g stroke="#b57a59" stroke-width="1.1" fill="none" opacity=".6" stroke-linecap="round">'
 '<path d="M326 560 L328 596 M334 556 L337 592 M341 552 L343 582 M34 560 L32 596 M26 556 L23 592 M19 552 L17 582"/>'
 '<path d="M310 540 Q316 552 318 566 M50 540 Q44 552 42 566"/></g>')
navel='<ellipse cx="180" cy="427" rx="3.2" ry="4.5" fill="#b37552" opacity=".7" filter="url(#sb2)"/>'

body=f'''<g id="bodyFull">
 <g id="skin5"><path d="{armR}"/><path d="{armL}"/><path d="{torso}"/></g>
 <use href="#skin5" fill="none" stroke="#8f5a3d" stroke-width="2.2" filter="url(#sb2)"/>
 <g filter="url(#volBig)"><use href="#skin5" fill="url(#sk5g)"/></g>
 <ellipse cx="180" cy="140" rx="26" ry="10" fill="#a8704f" opacity=".45" filter="url(#sb4)"/><path d="{headP}" fill="#f1c6a6" filter="url(#volHead)"/><path d="{headP}" fill="none" stroke="#8f5a3d" stroke-width="2" filter="url(#sb2)"/>
 {organs}
 {skeleton}
 {vessels}
 <use href="#skin5" fill="#f3c9a9" opacity=".2"/>
 {muscle}{navel}{fingers}
</g>'''
defs=defs.replace('</defs>','<linearGradient id="sk5g" x1="0" x2="1"><stop offset="0" stop-color="#e2a982"/><stop offset=".5" stop-color="#f3c9a9"/><stop offset="1" stop-color="#dfa47c"/></linearGradient></defs>')
out=defs.replace('</defs></svg>','')+body+'\n</defs></svg>'
open('figures/_body5_defs.html','w').write(out)
# preview
open('figures/_preview.html','w').write('<html><body style="margin:0;background:#fff;display:flex;gap:10px">'+out+'<svg viewBox="0 -10 360 1020" width="400"><use href="#bodyFull"/></svg><svg viewBox="60 160 240 360" width="420" style="overflow:hidden"><use href="#bodyFull"/></svg></body></html>')
print('ok')
