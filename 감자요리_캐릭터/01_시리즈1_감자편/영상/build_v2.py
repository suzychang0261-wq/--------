import os,subprocess,sys
W=sys.argv[1]; OUT=sys.argv[2]
clips=["01_V01_779450ce","02_V02_31c06dbf","03_V03_b2d1400d","04_V04_5adb3892","05_V05_fe75588c","05-1_V05-1_4ff703ce","05-2_V05-2_261d3fc3","06_V06_c0ac36d4","07_V07_627d7779"]
frames=[49,61,49,61,61,49,49,61,49]
tr=[("fadewhite",3),("fade",1),("fade",1),("fade",1),("fade",1),("slideleft",4),("slideleft",4),("fadewhite",3)]
fps=12; d=[f/fps for f in frames]
starts=[0.0]; offsets=[]; cum=d[0]
for i in range(8):
    t=tr[i][1]/fps; off=cum-t; offsets.append(off); starts.append(off); cum=off+d[i+1]
total=cum
KO=["안녕, 나 감자야.\\N한국에 온 지 200년 됐어.","내 고향은 남미 안데스 산맥.\\N사람들이 나를 키운 지 수천 년이야.","옛날 사람들은 나를\\N돌에 갈아 먹었대.","1500년대, 큰 배를 타고\\N바다 건너 유럽에 갔어.","근데 처음엔 다들\\N나를 무서워했어.","그런데 흉년이 들자\\N내가 배고픈 사람들을 살렸어.","중국을 지나, 산삼 캐러 온 사람들을 따라\\N조선 북쪽까지 왔대.","1824년, 드디어\\N조선 함경도에 도착!","나를 팔로우하고\\N다른 친구들 이야기도 많이 들어줘!"]
EN=["Hi, I'm Potato. 200 years in Korea.","My home: the Andes. Grown for thousands of years.","They ground me on stones.","1500s: across the sea to Europe.","At first, everyone was scared of me.","Then came famine. I fed the hungry.","Through China, with ginseng hunters, to Joseon's north.","1824: finally, Korea!","Follow me for more friends' stories!"]
def ts(x):
    cs=int(round(x*100)); h=cs//360000; m=cs//6000%60; s=cs//100%60; return f"{h}:{m:02d}:{s:02d}.{cs%100:02d}"
ass="""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: KO,Noto Sans CJK KR,38,&H00FFFFFF,&H00FFFFFF,&H00303030,&H64000000,1,0,0,0,100,100,0,0,1,3,1,8,40,40,110,1
Style: EN,Noto Sans CJK KR,25,&H00F0F0F0,&H00FFFFFF,&H00303030,&H64000000,0,1,0,0,100,100,0,0,1,2,1,8,40,40,225,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ends=starts[1:]+[total]
for i in range(9):
    ass+=f"Dialogue: 0,{ts(starts[i])},{ts(ends[i])},KO,,0,0,0,,{KO[i]}\n"
    ass+=f"Dialogue: 0,{ts(starts[i])},{ts(ends[i])},EN,,0,0,0,,{EN[i]}\n"
open(os.path.join(W,"sub_v2.ass"),"w",encoding="utf-8").write(ass)
args=["ffmpeg","-y","-loglevel","error"]
for c in clips: args+=["-i",os.path.join(W,"12fps",c+"_12fps.mp4")]
fc=""
for i in range(9):
    fc+=f"[{i}:v]settb=1/12288,fps=12,format=yuv420p[v{i}];[{i}:a]aresample=44100,aformat=channel_layouts=stereo[a{i}];"
pv,pa="v0","a0"
for i in range(8):
    typ,fr=tr[i]; t=fr/fps
    fc+=f"[{pv}][v{i+1}]xfade=transition={typ}:duration={t:.4f}:offset={offsets[i]:.4f}[x{i}];"
    fc+=f"[{pa}][a{i+1}]acrossfade=d={t:.4f}[y{i}];"
    pv,pa=f"x{i}",f"y{i}"
fc+=f"[{pv}]ass={os.path.join(W,'sub_v2.ass')}[vo]"
args+=["-filter_complex",fc,"-map","[vo]","-map",f"[{pa}]","-c:v","libx264","-crf","18","-pix_fmt","yuv420p","-r","12","-c:a","aac","-b:a","160k","-movflags","+faststart",OUT]
print("total",round(total,2)); subprocess.run(args,check=True)
