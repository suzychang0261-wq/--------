#!/bin/bash
# 자막 폰트 받기 (라이선스상 폰트 파일은 저장소에 올리지 않음, 형식 변환 금지 폰트는 원본 그대로 사용)
D="$(dirname "$0")/폰트"; mkdir -p "$D"; T=$(mktemp -d); cd "$T"
npm pack -q pretendard @noonnu/jeju-myeongjo >/dev/null
for f in *.tgz; do mkdir "${f%.tgz}"; tar xzf "$f" -C "${f%.tgz}"; done
cp pretendard-*/package/dist/public/static/alternative/Pretendard-{ExtraLight,Regular,Bold,ExtraBold}.ttf "$D"/
# 교보손글씨는 CapCut 기본 폰트 사용 (파일 변환·재배포 금지)
cp noonnu-jeju-myeongjo-*/package/fonts/jeju-myeongjo-400.ttf "$D"/JejuMyeongjo.ttf
# 나눔고딕: Linux는 apt-get install fonts-nanum, Windows는 네이버 나눔글꼴 페이지에서 설치
cp /usr/share/fonts/truetype/nanum/{NanumGothic,NanumGothicBold,NanumBarunpenB,NanumBarunpenR,NanumSquareRoundEB,NanumSquareRoundB}.ttf "$D"/ 2>/dev/null  # apt: fonts-nanum fonts-nanum-extra
ls "$D"
