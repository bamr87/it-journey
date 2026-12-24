/*
 * quest-figures.js — click (or Enter/Space) a quest figure to see it full size.
 *
 * A quest figure is proof of state: "this is what you should see now". At
 * phone width a 1,280-pixel capture is too small to read, so every figure
 * opens in a native <dialog> at its real size, where it can be scrolled.
 *
 * A figure is an image that stands alone in its paragraph inside the quest
 * body (docs/quests/SCREENSHOTS.md). Images inside links are left alone.
 * No dependencies; no effect when <dialog> is not supported.
 */
(function () {
  'use strict';

  var content = document.getElementById('quest-content');
  if (!content || typeof HTMLDialogElement === 'undefined') return;

  var dialog = null;

  function captionOf(img) {
    var holder = img.parentElement;
    var next = holder && holder.nextElementSibling;
    var em = next && next.children.length === 1 && next.firstElementChild;
    return em && em.tagName === 'EM' ? em.textContent : '';
  }

  function build() {
    dialog = document.createElement('dialog');
    dialog.className = 'quest-figure-zoom';
    dialog.innerHTML =
      '<button type="button" class="quest-figure-zoom__close">Close</button>' +
      '<img alt="">' +
      '<p class="quest-figure-zoom__caption"></p>';
    dialog.addEventListener('click', function (event) {
      // The backdrop, the image and the button all close it; the caption does not.
      if (!event.target.classList.contains('quest-figure-zoom__caption')) dialog.close();
    });
    document.body.appendChild(dialog);
  }

  function open(img) {
    if (!dialog) build();
    var full = dialog.querySelector('img');
    full.src = img.currentSrc || img.src;
    full.alt = img.alt;
    var caption = captionOf(img);
    var slot = dialog.querySelector('.quest-figure-zoom__caption');
    slot.textContent = caption;
    slot.hidden = !caption;
    dialog.addEventListener('close', function restore() {
      dialog.removeEventListener('close', restore);
      img.focus();
    });
    dialog.showModal();
  }

  var figures = content.querySelectorAll('p > img:only-child');
  Array.prototype.forEach.call(figures, function (img) {
    if (img.closest('a')) return;
    img.classList.add('quest-figure');
    img.tabIndex = 0;
    img.setAttribute('role', 'button');
    img.setAttribute('aria-label', 'Enlarge image: ' + (img.alt || 'figure'));
    img.addEventListener('click', function () { open(img); });
    img.addEventListener('keydown', function (event) {
      if (event.key === 'Enter' || event.key === ' ') {
        event.preventDefault();
        open(img);
      }
    });
  });
})();
