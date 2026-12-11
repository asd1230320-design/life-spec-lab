/* 생활스펙랩 — 링크 연결 스크립트 (외부 요청 없음)
 * 2026-12-11: 토스쇼핑 쉐어링크(data-toss) 자동 렌더링 + 버튼 문구 보존(data-keep-label)
 */
(function () {
  'use strict';

  function usable(url) {
    return typeof url === 'string' && /^https?:\/\/[^\s]+$/.test(url.trim());
  }

  /* 쿠팡 파트너스 */
  var links = window.COUPANG_LINKS || {};
  Array.prototype.forEach.call(document.querySelectorAll('[data-coupang]'), function (el) {
    var key = el.getAttribute('data-coupang');
    var url = links[key];

    if (usable(url)) {
      el.setAttribute('href', url.trim());
      el.setAttribute('target', '_blank');
      el.setAttribute('rel', 'sponsored noopener noreferrer');
      el.classList.remove('is-placeholder');
      el.removeAttribute('aria-disabled');
      // data-keep-label이 있으면 버튼에 쓴 문구를 그대로 둔다
      if (!el.hasAttribute('data-keep-label')) el.textContent = '쿠팡에서 가격 확인';
    } else {
      el.removeAttribute('href');
      el.classList.add('is-placeholder');
      el.setAttribute('aria-disabled', 'true');
      el.textContent = '[여기에 AF7829072 쿠팡 링크 삽입]';
    }
  });

  /* 토스쇼핑 쉐어링크 — 링크가 채워진 상품만 버튼을 보여 주고, 비어 있으면 숨긴다 */
  var toss = window.TOSS_LINKS || {};
  Array.prototype.forEach.call(document.querySelectorAll('[data-toss]'), function (el) {
    var url = toss[el.getAttribute('data-toss')];

    if (usable(url)) {
      el.setAttribute('href', url.trim());
      el.setAttribute('target', '_blank');
      el.setAttribute('rel', 'sponsored noopener noreferrer');
      el.hidden = false;
    } else {
      el.removeAttribute('href');
      el.hidden = true;
    }
  });

  var year = document.getElementById('year');
  if (year) {
    year.textContent = String(new Date().getFullYear());
  }
})();
