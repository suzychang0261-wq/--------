"""재료친구 자막 스타일 (참고 이미지 STYLE 02/04/05/06/08 학습 후 응용)
3단 위계: 인트로(첫 컷 제목) / 메인(이야기 문장) / 포인트(숫자·핵심어, 형광 박스) + 영어 한 줄
사용: python3 make_subs.py <style A|B> <out.ass> [cut번호(미리보기용, 0이면 전체 타임라인)]
"""
import sys
CUT = 4.0417  # Seedance 클립 길이

STYLES = {
 # A: STYLE 06 응용 (손글씨 + 분홍 형광 박스) - 재료친구 기본
 "A": """Style: INTRO,NanumSquareRound ExtraBold,62,&H00B0F3FF,&H00FFFFFF,&H00202020,&H00000000,0,0,0,0,100,100,1,0,1,5,0,8,30,30,0,1
Style: MAIN,NanumBarunpen,52,&H00FFFFFF,&H00FFFFFF,&H00202020,&H00000000,1,0,0,0,100,100,1,0,1,3.5,0,8,30,30,0,1
Style: POINT,NanumGothic,40,&H00141414,&H00FFFFFF,&H00F3D6FF,&H00000000,1,0,0,0,100,100,0,0,3,10,0,8,30,30,0,1
Style: EN,Pretendard,25,&H00FFFFFF,&H00FFFFFF,&H00303030,&H00000000,0,0,0,0,100,100,0,0,1,2.5,0,8,30,30,0,1""",
 # B: STYLE 04 응용 (제주명조 + 라임 박스) - 정보형 대안
 "B": """Style: INTRO,JejuMyeongjo,58,&H00FFFFFF,&H00FFFFFF,&H00202020,&H00000000,1,0,0,0,100,100,0,0,1,4,1,8,30,30,0,1
Style: MAIN,JejuMyeongjo,42,&H0000F1DA,&H00FFFFFF,&H00202020,&H00000000,1,0,0,0,100,100,0,0,1,3,0,8,30,30,0,1
Style: POINT,JejuMyeongjo,40,&H00141414,&H00FFFFFF,&H2B00F1DA,&H00000000,1,0,0,0,100,100,0,0,3,10,0,8,30,30,0,1
Style: EN,Pretendard,25,&H00FFFFFF,&H00FFFFFF,&H00303030,&H00000000,0,0,0,0,100,100,0,0,1,2.5,0,8,30,30,0,1""",
}

# 컷별: (인트로, 메인, 포인트, 영어)  메인 = 캐릭터가 말하듯, 포인트 = 숫자·핵심 동작어
CUTS = [
 ("갈리시아 문어 요리, 뽈뽀", "안녕, 나 문어야!", None, "Hi, I'm Octopus! Let's make Galician pulpo"),
 (None, "나도 끼워 줘!\\N소금물에 퐁당", "감자 2개", "Me too! Two potatoes, plop!"),
 (None, "갈리시아에선 나무 접시에 담아\\N나무가 물기를 먹어 줘", "나무 접시", "In Galicia, a wooden plate soaks up the water"),
 (None, "익은 감자는 도톰하게\\N착착착 깔아 줘", "착착착", "Thick potato slices, lay them down"),
 (None, "한 입씩 쏙쏙", "자숙문어 250g", "Octopus 250 g, piece by piece"),
 (None, "굵은소금 솔솔,\\N파프리카 톡톡", "소금 → 파프리카", "A little coarse salt, then paprika, tap tap"),
 (None, "마지막에 주르륵", "올리브유 2큰술", "Finally, olive oil, drizzle"),
 (None, "1인분 약 445kcal", "단백질 약 40g = 달걀 6개", "About 445 kcal, 40 g protein per serving"),
 (None, "단백질은 근육 같은 몸 조직의 재료\\N수프엔 달걀, 뽈뽀엔 내가 있지!", None, "Protein builds body tissue. I've got it covered!"),
]

def t(s):
    h=int(s//3600); m=int(s%3600//60); return f"{h}:{m:02d}:{s%60:05.2f}"

def events(i, start, end):
    intro, main, point, en = CUTS[i]
    y = 70; out = []
    def add(style, text, y, extra=""):
        out.append(f"Dialogue: 0,{t(start)},{t(end)},{style},,0,0,0,,{{\\an8\\pos(360,{y}){extra}}}{text}")
    if intro:
        add("INTRO", intro, y, "\\fad(150,0)"); y += 110
    if main:
        lines = main.count("\\N") + 1
        add("MAIN", main, y, "\\fad(120,0)"); y += 62 * lines + 24
    if point:
        # 포인트는 1초(동작 시작)에 톡 등장
        out.append(f"Dialogue: 1,{t(start+1.0)},{t(end)},POINT,,0,0,0,,{{\\an8\\pos(360,{y+10})\\fscx80\\fscy80\\t(0,150,\\fscx100\\fscy100)}}{point}")
        y += 80
    add("EN", en, y + 6)
    return out

def build(style, cut=0):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
{STYLES[style]}

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    if cut:  # 미리보기: 포인트까지 보이도록 0~5초 전부
        import re
        for e in events(cut-1, 0, 5):
            e = e.replace(t(1.0), t(0))
            e = re.sub(r"\\fad\([^)]*\)|\\fscx80\\fscy80|\\t\([^)]*\)", "", e)
            ev.append(e)
    else:
        for i in range(len(CUTS)): ev += events(i, i*CUT, (i+1)*CUT)
    return head + "\n".join(ev) + "\n"

if __name__ == "__main__":
    open(sys.argv[2], "w").write(build(sys.argv[1], int(sys.argv[3]) if len(sys.argv) > 3 else 0))
