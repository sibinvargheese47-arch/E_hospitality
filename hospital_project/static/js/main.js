/* ════════════════════════════════════════
   E-HOSPITALITY — MAIN JS
════════════════════════════════════════ */

document.addEventListener('DOMContentLoaded', function () {

  /* ── Animate bar fills on dashboard ── */
  document.querySelectorAll('.bar-fill').forEach(function (bar) {
    const target = bar.style.width;
    bar.style.width = '0%';
    requestAnimationFrame(function () {
      setTimeout(function () {
        bar.style.transition = 'width 0.8s cubic-bezier(0.4, 0, 0.2, 1)';
        bar.style.width = target;
      }, 80);
    });
  });

  /* ── Auto-dismiss alert banners after 4s ── */
  document.querySelectorAll('.alert-banner').forEach(function (el) {
    setTimeout(function () {
      el.style.transition = 'opacity 0.4s';
      el.style.opacity = '0';
      setTimeout(function () { el.remove(); }, 400);
    }, 4000);
  });

  /* ── Stat card entrance animation ── */
  const statCards = document.querySelectorAll('.stat-card');
  statCards.forEach(function (card, i) {
    card.style.opacity = '0';
    card.style.transform = 'translateY(14px)';
    setTimeout(function () {
      card.style.transition = 'opacity 0.4s ease, transform 0.4s ease';
      card.style.opacity = '1';
      card.style.transform = 'translateY(0)';
    }, 60 * i);
  });

  /* ── Panel entrance animation ── */
  const panels = document.querySelectorAll('.panel');
  panels.forEach(function (panel, i) {
    panel.style.opacity = '0';
    panel.style.transform = 'translateY(10px)';
    setTimeout(function () {
      panel.style.transition = 'opacity 0.35s ease, transform 0.35s ease';
      panel.style.opacity = '1';
      panel.style.transform = 'translateY(0)';
    }, 80 + 50 * i);
  });

  /* ── Style Django form inputs inside dashboard panels ── */
  document.querySelectorAll('.panel input[type=text], .panel input[type=email], .panel input[type=password], .panel input[type=date], .panel select, .panel textarea').forEach(function (el) {
    if (!el.classList.contains('rx-input') && !el.classList.contains('finput')) {
      el.classList.add('rx-input');
    }
  });

});
