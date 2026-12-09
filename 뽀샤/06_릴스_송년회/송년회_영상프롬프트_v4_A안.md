# 뽀샤 송년회 릴스 A안 "영혼 없는 풀메" 영상 프롬프트 v4 (2026-12-09)

## 설정
- 모델: seedance_2_0_mini, 720p, 9:16, 15초, 효과음 생성 켬, 견적 15크레딧
- 시작: 시작_동작선제거_eb9c7a69.png (힉스필드 업로드 media e9ebfc4f-6ddc-4715-9c84-00102d284b85)
- 끝: 끝_어색미소_05d93076 (job 05d93076-d7fa-4c98-96a9-b247a7f9ab2f)
- 캐릭터 참조: 시트 v2 (job 7cf99744-2e16-4f78-9328-942679d2b275)
- 자막(17:59 / 18:00 / 18:05)은 편집에서 얹는다. 영상 안 글자 금지.

## 컷별 보고
| 구간 | 장면 | 표정 | 카메라 |
|---|---|---|---|
| 0~3초 | 책상 위 뽀샤가 신나서 노트북을 덮음. 책상 위 폰이 한 번 진동하며 화면이 켜짐 | 눈 반달, 웃음 | 고정 |
| 3~6초 | 폰을 내려다보고 굳었다가 책상 위로 스르르 주저앉아 납작하게 녹아내림 | 눈 반쯤 감김, 입 축 처짐 | 아주 느린 밀기 시작 |
| 6~10초 | 천천히 일어나 손거울(콤팩트)을 열고 핑크 립밤을 기계적으로 바름 | 멍한 반쯤 감긴 눈 | 느린 밀기 |
| 10~15초 | 핑크 핸드백을 팔에 걸고 책상 위를 몇 걸음 카메라 쪽으로 걸어와 정면에서 멈춤 | 입 다문 어색한 억지 미소 | 끝 프레임 구도에 도착 |

## 자체 검토
1차
- 크기 기준: 끝 프레임에서도 뽀샤는 책상 위에 있고 머그·노트북보다 작거나 비슷하다. "의자에 앉음, 바닥 걷기" 표현을 넣지 않았다.
- 표정: 이빨 금지, 입 벌림 금지를 넣었다. 끝 미소는 끝 이미지를 그대로 따르도록 지정.
- 동작선 재발 방지: 만화 효과선·땀방울·글자 금지 문장 추가.
2차
- 4구간이 빽빽해 녹아내림→기립이 생략될 위험(추정). 초 단위 구간을 명시해 완화.
- 해 질 녘 빛이 영상 중 밤으로 바뀌지 않도록 "light stays the same dusk" 명시.
- 원거리 유지: 카메라는 끝 구도까지만 천천히 밀고 클로즈업 금지.

## 프롬프트 (영문)
(아래 generate 호출에 그대로 사용)
Real photographic office at dusk, warm desk lamp, soft pink-lavender sky in the window, the same light for the whole clip, it never turns to night. A small 30cm fluffy plush bear with a mustard scarf stands on top of the wooden desk; every object (laptop, mug, phone, chair) stays bigger than or as big as the bear. Static camera at first, then a very slow gentle push-in that ends exactly on the end image framing; never a close-up. 0-3s: the bear happily closes the laptop lid with both paws, eyes curved like happy crescents. At 2s the phone lying on the desk buzzes once and its screen lights up. 3-6s: the bear looks down at the phone and freezes, then slowly slumps and melts flat onto the desk like a deflated plush, eyes half-closed, mouth drooping. 6-10s: it slowly pushes itself back up, opens a small round compact mirror on the desk and mechanically applies a pink lip balm to its lips, staring blankly with half-closed eyes, lips becoming glossy. 10-15s: it hooks a dusty pink handbag on its arm, takes a few small soft waddling steps across the desk toward the camera, always facing front, and stops, ending with a tight closed-mouth awkward forced smile: lips pressed together, one corner barely lifted, slightly uneven, cheeks blushing, exactly like the end image. The bear has no teeth; the mouth never opens. Fur stays fine, soft, matte, light beige. No motion lines, no cartoon effect lines, no sweat drops, no sparkles, no text, no captions, no subtitles. Sound: quiet office ambience, a single phone vibration buzz, soft plush footsteps, no music, no speech.

## 생성 기록
- job 4543b671-215f-43e7-bd3d-56d088148b8e, 15크레딧
