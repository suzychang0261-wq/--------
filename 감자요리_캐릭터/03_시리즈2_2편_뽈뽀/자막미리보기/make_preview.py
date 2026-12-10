import subprocess, os
B="/home/user/--------/감자요리_캐릭터/03_시리즈2_2편_뽈뽀"
H=open("/home/user/--------/감자요리_캐릭터/02_시리즈2_감자수프/영상/자막_한영_감자수프1편_v3_11컷.ass").read().split("[Events]")[0]+"[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
cuts=[("P1_문어등장","안녕, 나 문어야!\\N오늘은 갈리시아식 문어 요리 뽈뽀","Hi, I'm Octopus! Today: Galician pulpo"),
("P2_감자퐁당","나도 끼워 줘!\\N감자 2개, 소금물에 퐁당","Me too! Two potatoes, plop!"),
("P3_나무접시","갈리시아에선 나무 접시에 담아\\N나무가 물기를 먹어 줘","In Galicia, a wooden plate soaks up the water"),
("P4_감자도미노","익은 감자는 도톰하게\\N착착착 깔아 줘","Thick potato slices, lay them down"),
("P5_문어올리기","자숙문어 250g\\N한 입씩 쏙쏙","Octopus 250 g, piece by piece"),
("P6_파프리카","굵은소금 솔솔,\\N파프리카 톡톡","A little coarse salt, then paprika, tap tap"),
("P7_올리브유","마지막에 올리브유 2큰술\\N주르륵","Finally, olive oil, drizzle"),
("P8_아령","1인분 약 445kcal\\N단백질 약 40g, 달걀 6개 분량!","About 445 kcal, 40 g protein per serving"),
("P9_이쑤시개","단백질은 근육 같은 몸 조직의 재료\\N수프엔 달걀, 뽈뽀엔 내가 있지!","Protein builds body tissue. I've got it covered!")]
os.makedirs(B+"/자막미리보기",exist_ok=True)
outs=[]
for i,(f,ko,en) in enumerate(cuts,1):
    a=f"c{i}.ass"; open(a,"w").write(H+f"Dialogue: 0,0:00:00.00,0:00:05.00,KO,,0,0,0,,{ko}\nDialogue: 0,0:00:00.00,0:00:05.00,EN,,0,0,0,,{en}\n")
    o=f"{B}/자막미리보기/{f}_자막.png"; outs.append(o)
    subprocess.run(["ffmpeg","-y","-v","error","-loop","1","-i",f"{B}/키프레임/{f}.png","-vf",f"scale=720:1280,ass={a}","-frames:v","1",o],check=True,stdin=subprocess.DEVNULL)
# grid 5x2
args=["ffmpeg","-y","-v","error"]
for o in outs: args+=["-i",o]
args+=["-f","lavfi","-i","color=black:s=720x1280","-filter_complex",
 "".join(f"[{i}]scale=360:640[s{i}];" for i in range(10))+"[s0][s1][s2][s3][s4]hstack=5[t];[s5][s6][s7][s8][s9]hstack=5[b];[t][b]vstack",
 "-frames:v","1",B+"/자막미리보기/P1-P9_자막미리보기.png"]
subprocess.run(args,check=True,stdin=subprocess.DEVNULL)
