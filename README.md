# 생활스펙랩 (Life Spec Lab)

생활 장비(공구·소형가전·차량용품)를 **제조사 공개 스펙**으로 비교하는 정적 사이트입니다.
GitHub Pages로 서빙하며 서버·DB·외부 라이브러리·애널리틱스가 없습니다. 비용 0원.

- 라이브: https://asd1230320-design.github.io/life-spec-lab/
- 호스팅: GitHub Pages (main 브랜치 루트, `.nojekyll`)

## 구조

```
index.html                     홈
posts/cordless-driver.html     무선 전동드라이버 3종 비교
posts/dehumidifier.html        원룸 제습기 3종 비교
posts/car-vacuum.html          차량용 무선 청소기 3종 비교
about.html                     소개·편집 원칙·대가성 고지
404.html                       없는 페이지
assets/style.css               전체 스타일
assets/site.js                 링크 연결 스크립트
assets/coupang-links.js        ★ 쿠팡 파트너스 링크 설정 (여기만 고치면 됨)
favicon.svg / robots.txt / sitemap.xml
```

## 쿠팡 파트너스 링크 넣는 순서 (중요)

1. **먼저 활동 채널 등록**: 쿠팡 파트너스 로그인 → [내 정보 관리] → 웹사이트(활동 채널)에
   `https://asd1230320-design.github.io/life-spec-lab/` 등록 → 승인 확인.
   ※ 미등록 사이트에 파트너스 링크를 먼저 노출하면 계정 이용제한 사유가 됩니다.
2. 파트너스에서 상품별 단축 링크(예: `https://link.coupang.com/a/XXXXXX`)를 만듭니다.
3. `assets/coupang-links.js`의 해당 키에 URL을 붙여 넣고 저장 → GitHub에 push.

```js
window.COUPANG_LINKS = {
  "drill-bosch-go3": "https://link.coupang.com/a/XXXXXX",
  ...
};
```

- 값이 비어 있으면 버튼이 `[여기에 AF7829072 쿠팡 링크 삽입]` 자리표시자로 표시됩니다.
- 값이 들어가면 자동으로 `쿠팡에서 가격 확인` 버튼이 되고, `rel="sponsored noopener noreferrer"`,
  새 창 열기가 적용됩니다.

## 글 추가할 때 지켜야 하는 것

- 글 하단에 대가성 문구를 **그대로** 넣습니다:
  `이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.`
- 비교표 아래에 **출처**를 적습니다(제조사 페이지, 판매처 표기, 확인 날짜).
- 공개되지 않은 수치는 추정하지 말고 `미공개`로 표기합니다.
- 측정하지 않은 것을 "써 봤다/재 봤다"로 쓰지 않습니다.
- 가격은 표에 고정하지 않고 구매 링크로 넘깁니다(변동·표기 불일치 방지).
- 새 글을 추가하면 `sitemap.xml`과 홈 카드 목록, 각 글의 "다음에 볼 글"에도 링크를 넣습니다.

## 로컬 확인

```bash
python3 -m http.server 8080 --directory .
# 브라우저에서 http://localhost:8080/life-spec-lab-경로 확인
```

현재 파일은 `/life-spec-lab/` 절대경로를 쓰므로, 로컬에서는 저장소를
`life-spec-lab` 폴더 안에 두고 상위에서 서버를 띄우면 그대로 확인됩니다.
