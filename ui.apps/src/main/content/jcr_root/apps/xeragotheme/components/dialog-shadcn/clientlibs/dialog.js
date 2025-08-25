(function () {
  function q(sel, root) { return (root||document).querySelector(sel); }
  function qa(sel, root){ return Array.prototype.slice.call((root||document).querySelectorAll(sel)); }

  qa('[data-dialog]').forEach(function(host){
    var trigger   = q('[data-trigger]', host);
    var content   = q('[data-content]', host);
    var overlayEl = q('[data-overlay-el]', host);
    var closeBtn  = q('[data-close]', host);
    var dismiss   = host.getAttribute('data-dismissible') !== 'false';
    var showOverlay = host.getAttribute('data-overlay') !== 'false';
    var openOnLoad  = host.getAttribute('data-open-on-load') === 'true';

    function open() {
      if (showOverlay) overlayEl.removeAttribute('hidden');
      content.removeAttribute('hidden');
      var focusable = qa('a,button,input,textarea,select,[tabindex]:not([tabindex="-1"])', content);
      if (focusable[0]) focusable[0].focus();
      document.body.style.overflow = 'hidden';
      host.setAttribute('data-open', 'true');
    }

    function close() {
      if (showOverlay) overlayEl.setAttribute('hidden', '');
      content.setAttribute('hidden', '');
      document.body.style.overflow = '';
      host.removeAttribute('data-open');
      if (trigger) trigger.focus();
    }

    if (trigger) trigger.addEventListener('click', open);
    if (closeBtn) closeBtn.addEventListener('click', close);

    if (dismiss) {
      document.addEventListener('keydown', function(e){
        if (host.getAttribute('data-open') === 'true' && e.key === 'Escape') close();
      });
      if (showOverlay && overlayEl) overlayEl.addEventListener('click', close);
      content.addEventListener('click', function(e){
        if (!dismiss) return;
        if (e.target === content && e.clientX === 0 && e.clientY === 0) return;
      });
    }

    if (openOnLoad) {
      window.requestAnimationFrame(open);
    }
  });
})();
