import re
def cr(pts, closed=True, t=0.5):
    """Catmull-Rom spline through points -> SVG cubic path."""
    n=len(pts); P=pts
    d=f"M{P[0][0]:.1f} {P[0][1]:.1f}"
    rng=range(n) if closed else range(n-1)
    for i in rng:
        p0=P[(i-1)%n] if closed or i>0 else P[i]
        p1=P[i]; p2=P[(i+1)%n]
        p3=P[(i+2)%n] if closed or i+2<n else p2
        c1=(p1[0]+(p2[0]-p0[0])*t/3, p1[1]+(p2[1]-p0[1])*t/3)
        c2=(p2[0]-(p3[0]-p1[0])*t/3, p2[1]-(p3[1]-p1[1])*t/3)
        d+=f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d+(" Z" if closed else "")
M=lambda pts:[(360-x,y) for x,y in pts]

# right half (viewer's right) of torso + leg, from neck down to crotch
half=[(207,128),(209,150),(222,166),(262,174),(296,186),(304,204),(296,232),(286,262),(282,300),(276,340),(268,378),(272,410),(282,452),(284,490),(280,560),(268,640),(256,712),(262,760),(260,820),(244,880),(234,922),(240,962),(246,986),(230,998),(204,998),(196,984),(198,930),(196,880),(192,800),(196,730),(192,650),(186,560),(181,506)]
body=half+M(half)[::-1]
torso_leg=cr(body)

arm=[(300,186),(322,192),(338,214),(342,250),(344,300),(342,350),(342,384),(350,420),(348,460),(336,500),(340,520),(344,556),(336,590),(324,598),(312,588),(306,556),(304,526),(312,500),(314,460),(310,420),(304,386),(298,350),(292,300),(288,262),(292,232)]
armR=cr(arm); armL=cr(M(arm))

head=[(180,2),(206,8),(222,30),(226,58),(222,84),(214,104),(200,120),(180,128),(160,120),(146,104),(138,84),(134,58),(138,30),(154,8)]
headP=cr(head)
hair=cr([(136,52),(140,22),(160,4),(180,0),(202,4),(222,22),(226,50),(216,36),(200,26),(180,24),(160,26),(144,36)])
earR=cr([(224,60),(232,58),(234,72),(230,88),(222,90)],closed=False)
earL=cr(M([(224,60),(232,58),(234,72),(230,88),(222,90)]),closed=False)

b3=open('tools/body3_legacy.html').read()
i=b3.index('<!-- trachea + oesophagus -->'); j=b3.index('<!-- leg muscles hint -->')
organs=b3[i:j]
# skeleton torso part (ribs, sternum, pelvis) from body3
si=b3.index('<!-- skeleton (faint) -->'); sj=b3.index('<!-- trachea + oesophagus -->')
skel=b3[si:sj]
skel=re.sub(r'<path d="M132 400 Q126 560[^"]*"[^/]*/>','',skel)
skel=re.sub(r'<path d="M48 120 Q40 200[^"]*"[^/]*/>','',skel)
defs_head=b3[:b3.index('<g id="bodyFull">')]
T='translate(180 180) scale(.965) translate(-180 -44)'

def line(pts,**a):
    attrs=' '.join(f'{k.replace("_","-")}="{v}"' for k,v in a.items())
    return f'<path d="{cr(pts,closed=False)}" {attrs}/>'
# limb skeleton + vessels
bones=''.join([
 line([(318,214),(324,300),(326,380)],stroke_width=9),line(M([(318,214),(324,300),(326,380)]),stroke_width=9),
 line([(326,392),(334,460),(328,500)],stroke_width=6),line(M([(326,392),(334,460),(328,500)]),stroke_width=6),
 line([(244,478),(236,600),(226,712)],stroke_width=11),line(M([(244,478),(236,600),(226,712)]),stroke_width=11),
 line([(226,736),(226,820),(222,910)],stroke_width=8),line(M([(226,736),(226,820),(222,910)]),stroke_width=8)])
kneecaps='<ellipse cx="226" cy="722" rx="11" ry="13"/><ellipse cx="134" cy="722" rx="11" ry="13"/>'
art=[(196,470),(214,520),(222,620),(218,720),(214,820),(214,920)]
vein=[(188,474),(206,520),(214,620),(212,720),(208,820),(208,920)]
armA=[(240,190),(300,206),(322,260),(320,380),(326,460),(322,540)]
armV=[(236,196),(296,214),(314,262),(312,380),(316,460),(314,540)]
vess=(f'<g fill="none" stroke-linecap="round" filter="url(#bl1)"><g stroke="#c8362f" stroke-width="2.6" opacity=".75">'
 +line(art)+line(M(art))+line(armA)+line(M(armA))
 +'<path d="M198 300 L196 440 Q194 460 190 470 M196 440 Q186 460 170 470"/><path d="M192 180 Q190 150 188 120"/></g>'
 +'<g stroke="#3f58a8" stroke-width="2.4" opacity=".55">'+line(vein)+line(M(vein))+line(armV)+line(M(armV))
 +'<path d="M184 300 L186 440"/><path d="M172 180 Q170 150 168 120"/></g></g>')

surf=('<g fill="none" stroke="#a8704f" stroke-linecap="round" opacity=".35" stroke-width="1.3">'
 '<path d="M184 182 Q232 174 296 188 M176 182 Q128 174 64 188"/>'   # clavicles
 '<path d="M184 246 Q214 268 252 258 Q270 250 276 232 M176 246 Q146 268 108 258 Q90 250 84 232"/>'  # pectorals
 '<path d="M180 190 L180 300"/>'
 '<path d="M150 312 Q180 320 210 312 M158 350 Q180 354 202 350 M162 386 Q180 388 198 386"/>'
 '<path d="M206 300 Q214 380 204 452 M154 300 Q146 380 156 452"/>'
 '<path d="M270 410 Q236 452 196 494 M90 410 Q124 452 164 494"/>'   # inguinal
 '<path d="M300 200 Q318 236 316 262 M60 200 Q42 236 44 262"/>'     # deltoid line
 '<path d="M168 128 Q170 150 164 168 M192 128 Q190 150 196 168"/>' # neck muscles
 '<path d="M210 724 Q226 742 242 724 M150 724 Q134 742 118 724"/></g>')
face=('<g stroke-linecap="round">'
 '<path d="M158 55 Q167 50 176 54 M184 54 Q193 50 202 55" stroke="#5e4030" stroke-width="2.4" fill="none" opacity=".8"/>'
 '<path d="M160 66 Q167 61 174 66 Q167 69 160 66 Z M186 66 Q193 61 200 66 Q193 69 186 66 Z" fill="#fff" stroke="#7a5642" stroke-width=".8"/>'
 '<circle cx="167" cy="65.5" r="2.3" fill="#4a3426"/><circle cx="193" cy="65.5" r="2.3" fill="#4a3426"/>'
 '<path d="M181 64 L178 84 Q181 88 186 85" stroke="#b07454" stroke-width="1.4" fill="none" opacity=".8"/>'
 '<path d="M170 99 Q175 97 180 98 Q185 97 190 99 Q180 104 170 99 Z" fill="#c07a6a" opacity=".8"/></g>')
# finger hints
fingers=('<g stroke="#b37c5c" stroke-width="1" opacity=".5" fill="none"><path d="M318 562 L320 590 M326 562 L329 590 M334 560 L336 584 M42 562 L40 590 M34 562 L31 590 M26 560 L24 584"/></g>')
brain=('<g transform="translate(180 50) scale(1.05) translate(-180 -50)">'
 '<path d="M144 46 Q146 12 180 10 Q214 12 216 46 Q214 66 196 68 Q180 72 164 68 Q146 64 144 46 Z" fill="url(#brainG)" filter="url(#orgTex)" opacity=".85"/>'
 '<g stroke="#c08088" fill="none" stroke-width="1.1" opacity=".7"><path d="M154 30 Q164 20 174 30 Q184 40 194 28 Q204 18 210 34"/><path d="M152 48 Q164 38 176 46 Q188 54 200 44 Q208 38 212 50"/><path d="M180 12 L180 66"/></g></g>')

out=defs_head+f'''<g id="bodyFull">
 <g id="skin4"><path d="{armR}"/><path d="{armL}"/><path d="{torso_leg}"/><path d="{headP}"/></g>
 <use href="#skin4" fill="url(#skinX)" stroke="#9c6747" stroke-width="2.6"/>
 <use href="#skin4" fill="url(#skinX)"/>
 <path d="{headP}" fill="url(#headG)"/>
 <path d="{earR}" fill="#e0a581" stroke="#a8704f"/><path d="{earL}" fill="#e0a581" stroke="#a8704f"/>
 <g opacity=".93">
  {vess}
  <g fill="none" stroke="#fbf6ee" stroke-linecap="round" opacity=".5">{bones}</g>
  <g fill="#fbf6ee" opacity=".45">{kneecaps}</g>
  <g transform="{T}">{skel}{organs}</g>
 </g>
 <use href="#skin4" fill="#f4d3bb" opacity=".2"/>
 <path d="{hair}" fill="#3e2a1f"/>
 {surf}{face}{fingers}
</g>
 </defs>
</svg>'''
open('figures/_body4_defs.html','w').write(out)
print('ok',len(out))
