/* 생활스펙랩 — 링크 연결 스크립트 (외부 요청 없음) */
(function () {
  'use strict';
  var links = window.COUPANG_LINKS || {};
  var nodes = document.querySelectorAll('[data-coupang]');

  Array.prototype.forEach.call(nodes, function (el) {
    var key = el.getAttribute('data-coupang');
    var url = links[key];
    var ok = typeof url === 'string' && /^https?:\/\/[^\s]+$/.test(url.trim());

    if (ok) {
      el.setAttribute('href', url.trim());
      el.setAttribute('target', '_blank');
      el.setAttribute('rel', 'sponsored noopener noreferrer');
      el.classList.remove('is-placeholder');
      el.removeAttribute('aria-disabled');
      el.textContent = '쿠팡에서 가격 확인';
    } else {
      el.removeAttribute('href');
      el.classList.add('is-placeholder');
      el.setAttribute('aria-disabled', 'true');
      el.textContent = '[여기에 AF7829072 쿠팡 링크 삽입]';
    }
  });

  var year = document.getElementById('year');
  if (year) {
    year.textContent = String(new Date().getFullYear());
  }
})();
