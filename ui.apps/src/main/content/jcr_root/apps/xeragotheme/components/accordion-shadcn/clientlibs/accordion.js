(function(){
  function qa(sel, root){return Array.prototype.slice.call((root||document).querySelectorAll(sel));}
  qa('[data-accordion]').forEach(function(host){
    qa('[data-item]', host).forEach(function(item){
      var summary = item.querySelector('[data-trigger]');
      if (!summary) return;
      summary.addEventListener('click', function(){
        // optional: close siblings if you want single-open behavior
        // qa('[data-item][open]', host).forEach(function(openItem){
        //   if (openItem !== item) openItem.removeAttribute('open');
        // });
      });
    });
  });
})();
