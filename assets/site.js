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
  const mobileCta = document.querySelector('.mobile-cta');
  const mainCta = document.querySelector('[data-location="hero"], .final-cta [data-whatsapp]');
  function updateMobileCta() {
    if (!mobileCta || !mainCta) return;
    const bannerBounds = banner.getBoundingClientRect();
    const bannerInView = !banner.hidden && bannerBounds.bottom > 0 && bannerBounds.top < innerHeight;
    mobileCta.hidden = mainCta.getBoundingClientRect().bottom > 0 || bannerInView;
  }
  if (mobileCta && mainCta) {
    window.addEventListener('scroll', updateMobileCta, { passive: true });
    window.addEventListener('resize', updateMobileCta);
    updateMobileCta();
  }
  let privacyTrigger;
  document.querySelectorAll('[data-consent]').forEach(button => button.addEventListener('click', () => {
    const accepted = button.dataset.consent === 'accept';
    try { localStorage.setItem('jw-consent-v1', JSON.stringify({ accepted, time:Date.now() })); } catch (_) {}
    applyConsent(accepted); banner.hidden = true;
    if (privacyTrigger) {
      privacyTrigger.focus();
      privacyTrigger = undefined;
    } else {
      mainCta?.focus();
    }
    updateMobileCta();
    // Unload already running third-party tags when permission is withdrawn.
    if (!accepted && loaded) location.reload();
  }));
  document.querySelectorAll('[data-privacy-settings]').forEach(button => button.addEventListener('click', () => {
    privacyTrigger = button;
    banner.hidden = false;
    banner.querySelector('button').focus();
    updateMobileCta();
  }));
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
  const deferredPhotos = document.querySelectorAll('[data-deferred-photo]');
  function loadPhoto(placeholder) {
    const template = placeholder.nextElementSibling;
    placeholder.replaceWith(template.content.cloneNode(true));
    template.remove();
  }
  if (deferredPhotos.length && 'IntersectionObserver' in window) {
    const photoObserver = new IntersectionObserver(entries => {
      entries.forEach(({ target, isIntersecting }) => {
        if (!isIntersecting) return;
        photoObserver.unobserve(target);
        loadPhoto(target);
      });
    }, { rootMargin: '220px 0px' });
    deferredPhotos.forEach(photo => photoObserver.observe(photo));
  } else {
    deferredPhotos.forEach(loadPhoto);
  }
  const filters = document.querySelector('[data-project-filters]');
  if (filters) {
    const category = filters.querySelector('select');
    const status = filters.querySelector('[role="status"]');
    const photos = document.querySelectorAll('[data-project-category]');
    category.addEventListener('change', () => {
      let count = 0;
      photos.forEach(photo => {
        photo.hidden = Boolean(category.value) && photo.dataset.projectCategory !== category.value;
        if (!photo.hidden) count++;
      });
      status.textContent = count === 1 ? '1 foto' : `${count} fotos`;
    });
    filters.hidden = false;
  }
  const quote = document.querySelector('[data-guided-quote]');
  if (quote) {
    const service = quote.elements.namedItem('service');
    const property = quote.elements.namedItem('property');
    const review = quote.querySelector('.quote-review');
    const message = review.querySelector('textarea');
    const link = review.querySelector('[data-whatsapp]');
    quote.addEventListener('submit', event => {
      event.preventDefault();
      const serviceName = service.selectedOptions[0].textContent.toLocaleLowerCase('pt-BR');
      const text = `Olá! Gostaria de solicitar um orçamento de ${serviceName} em Porto Alegre. Tipo de imóvel: ${property.value}.`;
      const destination = new URL(link.href);
      destination.searchParams.set('text', text);
      link.href = destination.href;
      link.dataset.service = service.value;
      message.value = text;
      review.hidden = false;
      message.focus();
    });
    quote.addEventListener('change', () => {
      review.hidden = true;
    });
    quote.hidden = false;
  }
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
