(() => {
  'use strict';
  const menu = document.querySelector('.menu-toggle');
  const nav = document.querySelector('#navigation');
  function closeMenu() { nav.classList.remove('open'); menu.setAttribute('aria-expanded', 'false'); }
  menu.addEventListener('click', () => { const open = menu.getAttribute('aria-expanded') !== 'true'; menu.setAttribute('aria-expanded', String(open)); nav.classList.toggle('open', open); });
  nav.addEventListener('click', e => { if (e.target.closest('a')) closeMenu(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) { closeMenu(); menu.focus(); } });
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  const denied = { ad_storage: 'denied', analytics_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' };
  gtag('consent', 'default', denied);
  gtag('set', 'ads_data_redaction', true);
  let choice = null;
  try { choice = JSON.parse(localStorage.getItem('jw-consent-v1')); if (!choice || Date.now() - choice.time > 15552000000) choice = null; } catch (_) {}
  let analyticsAllowed = false;
  let loaded = false;
  function applyConsent(accepted) {
    analyticsAllowed = accepted;
    gtag('consent', 'update', accepted ? { ad_storage:'granted', analytics_storage:'granted', ad_user_data:'granted', ad_personalization:'granted' } : denied);
    if (accepted && !loaded) {
      loaded = true;
      window.dataLayer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });
      const tag = document.createElement('script'); tag.async = true; tag.src = 'https://www.googletagmanager.com/gtm.js?id=GTM-MM2R96B3'; document.head.appendChild(tag);
    }
  }
  const banner = document.querySelector('#consent');
  if (choice) applyConsent(choice.accepted === true); else banner.hidden = false;
  document.querySelectorAll('[data-consent]').forEach(button => button.addEventListener('click', () => {
    const accepted = button.dataset.consent === 'accept';
    try { localStorage.setItem('jw-consent-v1', JSON.stringify({ accepted, time:Date.now() })); } catch (_) {}
    applyConsent(accepted); banner.hidden = true;
    // Unload already running third-party tags when permission is withdrawn.
    if (!accepted && loaded) location.reload();
  }));
  document.querySelectorAll('[data-privacy-settings]').forEach(button => button.addEventListener('click', () => { banner.hidden = false; banner.querySelector('button').focus(); }));
  document.addEventListener('click', e => {
    const link = e.target.closest('a[data-whatsapp]');
    if (!link || !analyticsAllowed) return;
    // Only a click, never proof of a conversation. No href, query string or message is sent.
    const normalNavigation = e.button === 0 && !e.ctrlKey && !e.metaKey && !e.shiftKey && !e.altKey;
    let navigated = false;
    const navigate = () => { if (normalNavigation && !navigated) { navigated = true; location.assign(link.href); } };
    if (normalNavigation) { e.preventDefault(); setTimeout(navigate, 800); }
    window.dataLayer.push({event:'whatsapp_click',service:link.dataset.service,cta_location:link.dataset.location,page_path:location.pathname,eventCallback:navigate,eventTimeout:700});
  });
  const dialog = document.querySelector('#lightbox');
  if (dialog) {
    let trigger;
    document.querySelectorAll('[data-photo]').forEach(button => button.addEventListener('click', () => {
      trigger = button; dialog.querySelector('img').src = button.dataset.photo; dialog.querySelector('img').alt = button.dataset.caption;
      dialog.querySelector('#photo-caption').textContent = button.dataset.caption; dialog.showModal();
    }));
    dialog.querySelector('button').addEventListener('click', () => dialog.close());
    dialog.addEventListener('click', e => { if (e.target === dialog) dialog.close(); });
    dialog.addEventListener('close', () => trigger?.focus());
  }
})();
