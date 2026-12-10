# 계절체중 캐러셀: 미드저니 한글 샷 설명·멀티샷 검수 (v2, 2026-12-10)

기준: 계절체중_기획_v1.md의 v2 캐러셀안(8장, 4:5). 1월 컷은 클라우드에서 힉스필드로 생성 완료(이미지_v1/01_1월_832a8c19.png).
미드저니 생성 대상: 4월, 7월, 10월, 12월, 체중계 5장.

## 1. 고정 요소 (1월 컷 기준)
| 항목 | 고정값 |
|---|---|
| 구도 | 정면 눈높이, 꿀색 나무 전신 거울이 화면 거의 전체, 거울 위쪽 끝이 둥근 아치형 |
| 방 (거울 속) | 가운데 창문, 양쪽 민트 커튼, 왼쪽 침대·협탁·스탠드, 오른쪽 라탄 바구니, 꿀색 마루 |
| 뽀샤 위치 | 거울 가운데 아래, 거울 높이의 약 45%, 정면 |
| 뽀샤 고정 | 머리 크기·귀·정수리 털 뭉치·볼터치·도톰한 입술·크림 배·배꼽·머스터드 스카프 |
| 문구 자리 | 위쪽 22%(거울 속 천장·벽)는 비워 둠 |
| 체형 변화 | 머리 크기는 그대로, 배·허리·팔다리 두께만 바뀜 |

## 2. 한글 샷 설명
| 장 | 창밖 | 옷·소품 | 체형 | 표정·자세 |
|---|---|---|---|---|
| 4월 | 벚꽃, 봄 햇살 | 연한 분홍 가디건(앞 열림), 스카프 | 1월보다 배가 조금 들어감 | 뿌듯한 작은 미소, 입 다묾, 두 앞발 모음 |
| 7월 | 짙은 초록 잎, 쨍한 여름빛 | 흰 민소매 티, 작은 밀짚모자(정수리 털 뭉치는 모자 위로 살짝), 스카프 없음 | 1년 중 가장 날씬, 허리 잘록 | 한 앞발 허리에 얹고 자신만만 포즈, 입 다문 만족 미소 |
| 10월 | 빨강·주황 단풍 | 오트밀 니트, 스카프 | 7월과 비슷하게 날씬 | 편안하고 여유로운 얼굴, 입 다묾 |
| 12월 | 저녁, 창틀에 따뜻한 전구 줄, 눈. 트리는 방 오른쪽 바구니 자리에 작게 | 두꺼운 크림 패딩, 볼록한 배 때문에 지퍼가 안 잠김, 머리에 작은 종이 고깔모자, 스카프 | 배가 크게 볼록, 1월보다 통통 | 무표정 멍한 눈, 입 다묾 |
| 체중계 (1월 1일) | 거울 아님. 작은 욕실, 연민트 타일 | 1월과 같은 흰 헤어밴드 + 스카프(1월로 돌아가는 루프) | 12월처럼 통통 | 뽀샤보다 큰 흰 체중계 위에서 내려다봄, 어깨 처짐, 귀 처짐, 입 다문 채 볼 부풀린 한숨 |

## 3. 멀티샷 검수
| 항목 | 위험 | 대책 |
|---|---|---|
| 각도·구도 | 장마다 거울·방 배치가 바뀜 | 1월 컷을 첨부해 "프롬프트로 편집"으로 사용(송년회 때 구도가 거의 그대로 유지됨), 프롬프트에 same mirror, same room layout 명시 |
| 체형 낙차 | 인형이라 날씬하게 하면 다른 캐릭터처럼 보임 | 머리 크기 고정 문장, 7월은 허리만 잘록. 생성 후 1·7·12월을 나란히 놓고 비교 |
| 캐릭터 참조 | 출근컷을 넣으면 안경·후드가 따라옴 | 출근컷 대신 기준 시트 v2 + 1월 컷 사용 |
| 시선 | 거울 속 뽀샤가 카메라 아닌 옆을 봄 | facing the mirror, looking at its own reflection 명시 |
| 12월 트리 | 창밖 트리는 어색함 | 트리를 방 안 오른쪽에 작게, 창틀엔 전구 줄 |
| 7월 모자 | 정수리 털 뭉치가 가려져 캐릭터 약해짐 | 작은 모자를 뒤로 살짝 걸침, 털 뭉치가 보이게 |
| 체중계 | 숫자·글자 생성, 치아 노출 | 표시창 빈칸, 숫자 금지, 입 다문 한숨 |
| 문구 자리 | 위쪽에 소품이 올라옴 | 위쪽 22%는 거울 속 천장·벽만 |
| 금지 | 안경, 휴대폰, 사람, 글자 | 모든 프롬프트 끝에 공통 문장 |

## 4. 미드저니 프롬프트 (첨부: 1월 컷 + 시트 v2, 프롬프트로 편집, --ar 4:5 --raw)
공통 끝 문장: The bear's head size, ears, fur tuft, blush, plump glossy rose-brown lips, cream belly with belly button stay exactly the same; only the belly and waist change. Top 22% of the frame is plain ceiling and wall in the reflection. No glasses, no phone, no people, no text, no numbers --ar 4:5 --raw

4월: Real photograph, same bedroom, same tall honey wooden arched mirror, same camera angle and same room layout as the reference. In the mirror the same small fluffy plush bear stands in the center facing its reflection, belly slightly smaller than in January, wearing an open light dusty-pink cardigan and the mustard knit scarf, proud little closed-mouth smile, paws together. The window behind shows pink cherry blossoms in soft spring sunlight. + 공통 끝 문장

7월: Real photograph, same bedroom, same tall honey wooden arched mirror, same camera angle and same room layout as the reference, bright summer light. In the mirror the same small fluffy plush bear at its slimmest of the year, noticeably slim waist, wearing a sleeveless white top and a small straw hat tipped back so the fur tuft still sticks up, one paw on its hip in a confident pose, satisfied closed-mouth smile, no scarf. The window shows lush deep green leaves. + 공통 끝 문장

10월: Real photograph, same bedroom, same tall honey wooden arched mirror, same camera angle and same room layout as the reference, warm autumn afternoon light. In the mirror the same small fluffy plush bear still slim, wearing a cozy oatmeal knit sweater and the mustard knit scarf, relaxed calm face, mouth closed. The window shows red and orange maple leaves. + 공통 끝 문장

12월: Real photograph, same bedroom, same tall honey wooden arched mirror, same camera angle and same room layout as the reference, evening, warm string lights along the window frame, snow outside, a small decorated Christmas tree in the right corner where the basket was. In the mirror the same small fluffy plush bear now very chubby with a big round belly bulging out, wearing a thick puffy cream padded jacket whose zipper cannot close over the belly, the mustard scarf, a small paper party hat on its head, deadpan blank stare, mouth closed. + 공통 끝 문장

체중계: Real photograph, small bright bathroom with pale mint tiles and cream walls, low camera, faded film highlights. The same small chubby fluffy plush bear with a round belly, wearing the white sports headband and the mustard knit scarf, stands on a large white bathroom scale much bigger than its feet, looking down at the scale, shoulders dropped, ears drooping, cheeks puffed in a long sigh, mouth closed. The scale display is blank. + 공통 끝 문장 (첨부는 시트 v2 + 1월 컷, 1월 컷은 캐릭터 참고용)

## 5. 진행
수지 확정 → 미드저니 5종 각 4장 생성(힉스필드 0크레딧) → 1·7·12월 나란히 비교 검수 → 고른 5장을 이미지_v1/02_4월~06_체중계로 저장.

## 6. 생성·검수 (12-10, 미드저니, 첨부: 1월 컷+시트 v2 프롬프트로 편집, 체중계는 시트만)
| 장 | 1차 | 재생성 | 추천 |
|---|---|---|---|
| 4월 | 통과, 거울·방 고정 | - | MJ_후보/02_4월_MJ_11c2cf24_1 |
| 7월 | 불합격: 1월과 체형 거의 같음 | 날씬 문장 강화, 머리보다 몸이 가늘게 → 통과 | MJ_후보/03_7월_MJv2_ac17e5bc_0 |
| 10월 | 불합격: 헤어밴드가 따라옴 | no headband 명시 → 통과 | MJ_후보/04_10월_MJv2_167ee857_1 |
| 12월 | 통과. _2는 지퍼가 다 잠겨 제외 | - | MJ_후보/05_12월_MJ_36b0715c_1 (배가 지퍼 아래로 삐져나옴) |
| 체중계 | 통과, 표시창 4장 모두 빈칸, 입 다문 한숨 | - | MJ_후보/06_체중계_MJ_228f7552_1 |
남은 점: 체중계가 바닥이 아니라 타일 선반 위, 체중계가 발보다 조금 큰 정도(뽀샤보다 크지는 않음). 캐러셀에서는 문제 없다고 판단.
