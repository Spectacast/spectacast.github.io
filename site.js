// The site's moving pictures (src/visuals.py): each plays only while it is on screen, has a button to pause
// it, and stays a still for visitors who switched motion off in their system until they press Play.
(function () {
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var figures = document.querySelectorAll('[data-viz]');

  function setUp(figure) {
    // A loop recorded for light and for dark pages has two videos; the style sheet shows one of them.
    var videos = figure.querySelectorAll('video');
    function shown() {
      for (var i = 0; i < videos.length; i++) if (videos[i].offsetWidth) return videos[i];
      return videos[0];
    }
    var button = figure.querySelector('.viz-pp');
    var stopped = still;      // the visitor's own choice
    var visible = false;
    // A story in steps builds up once and starts again. A picture that cycles (the venue) shows one step at a
    // time, each complete in itself: it can be stepped by hand, also by visitors who switched motion off.
    var cycle = figure.hasAttribute('data-cycle');
    var steps = (cycle || !still) && +figure.dataset.steps || 0, beat = cycle ? 1 : 0, timer = 0;
    var every = +figure.dataset.beat || 1300;
    var tabs = figure.querySelectorAll('[data-go]');
    function show(n) {
      figure.dataset.step = n;
      for (var i = 0; i < tabs.length; i++) tabs[i].setAttribute('aria-pressed', +tabs[i].dataset.go === n ? 'true' : 'false');
    }
    if (steps) show(beat);

    function apply() {
      var run = visible && !stopped;
      var video = shown();
      if (video) {
        for (var i = 0; i < videos.length; i++) if (videos[i] !== video) videos[i].pause();
        if (run) {
          var p = video.play();   // the file is fetched now, not before (preload="none")
          // The browser may refuse to start it (a phone saving power): then it is stopped, and the button says so.
          if (p && p.catch) p.catch(function () { if (!stopped && video.paused) { stopped = true; label(); } });
        } else {
          video.pause();
        }
      } else {
        figure.classList.toggle('paused', !run);
        if (steps) {
          // Only start or stop the beat when that changes: the browser reports on scrolling many times over.
          if (run) { if (!timer) timer = setInterval(next, every); }
          else { clearInterval(timer); timer = 0; }
        }
      }
      label();
    }
    // A story told in steps: one more every beat, three beats on the last, then from the start.
    function next() {
      if (cycle) { beat = beat >= steps ? 1 : beat + 1; show(beat); return; }
      beat = beat >= steps + 3 ? 0 : beat + 1;
      figure.dataset.step = Math.min(beat, steps);
    }
    function label() {
      if (button) button.textContent = stopped ? button.dataset.play : button.dataset.pause;
    }

    // An animated explanation moves only once this script is here to pause it; until then it is its still.
    if (!videos.length && !still) figure.classList.add('on');
    for (var t = 0; t < tabs.length; t++) tabs[t].addEventListener('click', function () {
      // Picking a step is looking at it: it stays until Play is pressed.
      beat = +this.dataset.go; show(beat);
      clearInterval(timer); timer = 0;
      stopped = true; apply();
    });
    if (button && (videos.length || !still || cycle)) {
      button.hidden = false;
      button.addEventListener('click', function () {
        stopped = !stopped;
        // Whoever presses Play is looking at it, however little of it the window shows.
        if (!stopped) visible = true;
        // A story in steps is paused on its whole picture, not on a half-built one, and plays again from the start.
        if (steps && !cycle) { beat = 0; if (stopped) delete figure.dataset.step; else figure.dataset.step = 0; }
        apply();
      });
    }
    if ('IntersectionObserver' in window) {
      // On screen: a good third of it, or, when it is taller than the window, half the window.
      new IntersectionObserver(function (entries) {
        var e = entries[entries.length - 1];
        visible = e.isIntersecting && (e.intersectionRatio >= 0.35 || e.intersectionRect.height >= window.innerHeight * 0.5);
        apply();
      }, { threshold: [0, 0.1, 0.2, 0.35, 0.5, 0.75] }).observe(figure);
    } else {
      visible = true;
      apply();
    }
  }
  figures.forEach(setUp);

  // The menus of the header: they open on hover and on keyboard focus without this script; here a click or a
  // tap opens and closes them, Escape closes them, and so does a click anywhere else.
  var menus = document.querySelectorAll('.site-head .menu');
  function closeAll(except) {
    for (var i = 0; i < menus.length; i++) if (menus[i] !== except) {
      menus[i].classList.remove('open');
      menus[i].querySelector('.menu-btn').setAttribute('aria-expanded', 'false');
    }
  }
  menus.forEach(function (menu) {
    var btn = menu.querySelector('.menu-btn');
    function toggle(e) {
      e.preventDefault();
      var open = !menu.classList.contains('open');
      closeAll(menu);
      menu.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    }
    // With this script the link is a button: Space works on it as well as Enter.
    btn.setAttribute('role', 'button');
    btn.addEventListener('click', toggle);
    btn.addEventListener('keydown', function (e) { if (e.key === ' ' || e.key === 'Spacebar') toggle(e); });
    // Leaving the menu with the keyboard closes it.
    menu.addEventListener('focusout', function (e) {
      if (e.relatedTarget && !menu.contains(e.relatedTarget)) { menu.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); }
    });
  });
  document.addEventListener('click', function (e) { if (!e.target.closest || !e.target.closest('.site-head .menu')) closeAll(); });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var was = document.querySelector('.site-head .menu.open .menu-btn');
    closeAll();
    if (was) was.focus();
    var sheet = document.querySelector('.site-head .burger[open]');
    if (sheet) { sheet.open = false; sheet.querySelector('summary').focus(); }
  });
  var burger = document.querySelector('.site-head .burger');
  if (burger) burger.addEventListener('focusout', function (e) {
    if (e.relatedTarget && !burger.contains(e.relatedTarget)) burger.open = false;
  });
  if (menus.length) document.documentElement.classList.add('js');

  // The overview film plays in a box over the page; where a browser has no <dialog>, the link opens the file.
  var box = document.querySelector('dialog.film-box');
  if (box && box.showModal) {
    var film = box.querySelector('video');
    document.querySelectorAll('a[data-film]').forEach(function (link) {
      link.setAttribute('role', 'button');
      link.addEventListener('click', function (e) {
        e.preventDefault();
        box.showModal();
        var p = film.play();
        if (p && p.catch) p.catch(function () {});
      });
    });
    box.addEventListener('close', function () { film.pause(); });
    // A click beside the film closes the box.
    box.addEventListener('click', function (e) { if (e.target === box) box.close(); });
  }

  // The contact form goes to Spectacast Account, which sends it on by email. When that cannot be done
  // (no connection, too many messages, the server is away), the page says so and hands the message to the
  // visitor's own email program, so that nothing typed is lost.
  var form = document.querySelector('form[data-contact]');
  if (form && window.fetch) {
    var topic = form.elements.topic, status = form.querySelector('.c-status'), send = form.querySelector('button[type="submit"]');
    var sendWord = send.textContent;
    var to = function () { return topic.options[topic.selectedIndex].getAttribute('data-to'); };
    var showTopic = function () { form.setAttribute('data-topic', topic.value); };
    // A link such as /contact/?about=support opens the form on that subject.
    var about = /[?&]about=(\w+)/.exec(location.search);
    if (about) for (var k = 0; k < topic.options.length; k++) if (topic.options[k].value === about[1]) topic.selectedIndex = k;
    topic.addEventListener('change', showTopic);
    showTopic();
    form.hidden = false;
    var say = function (text, link) {
      status.textContent = text ? text + ' ' : '';
      if (link) { var a = document.createElement('a'); a.href = link.href; a.textContent = link.text; status.appendChild(a); }
    };
    var mailto = function (d) {
      var body = d.message + '\n\n' + d.name + (d.company ? '\n' + d.company : '') + (d.halls ? '\n' + form.elements.halls.parentNode.firstChild.firstChild.textContent.trim() + ': ' + d.halls : '') +
        (d.date ? '\n' + form.elements.date.parentNode.firstChild.firstChild.textContent.trim() + ': ' + d.date : '');
      return 'mailto:' + to() + '?subject=' + encodeURIComponent(form.getAttribute('data-subject') + ': ' + topic.options[topic.selectedIndex].textContent) + '&body=' + encodeURIComponent(body);
    };
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (send.disabled) return;
      var d = { lang: form.getAttribute('lang') };
      ['topic', 'name', 'email', 'company', 'halls', 'date', 'message', 'website'].forEach(function (n) { d[n] = form.elements[n].value.trim(); });
      if (d.topic !== 'demo') { d.halls = ''; d.date = ''; }
      send.disabled = true; send.textContent = form.getAttribute('data-sending'); say('');
      var again = function () { send.disabled = false; send.textContent = sendWord; };
      var byMail = function () { again(); say(form.getAttribute('data-fallback'), { href: mailto(d), text: form.getAttribute('data-open') }); };
      fetch('/account/api/contact', { method: 'POST', headers: { 'content-type': 'application/json', 'x-account': '1' }, body: JSON.stringify(d) })
        .then(function (res) {
          if (res.status === 201) {
            form.classList.add('sent');
            var done = form.querySelector('.c-done'); done.hidden = false; done.focus();
          } else if (res.status === 429) { again(); say(form.getAttribute('data-many'), { href: mailto(d), text: to() }); }
          else if (res.status === 400) {
            // The browser checks the same things before sending; this is for one that did not.
            again();
            res.json().then(function (j) { var f = form.elements[{ need_name: 'name', bad_email: 'email', need_message: 'message' }[j.error]]; if (f) f.focus(); }, function () {});
          } else byMail();
        }, byMail);
    });
  }

  // Rows that scroll sideways on a phone: the chip that was picked, or the card that has the focus, comes into view.
  document.querySelectorAll('.rs > input').forEach(function (input) {
    input.addEventListener('change', function () {
      var label = document.querySelector('.rs-list label[for="' + input.id + '"]');
      if (label && label.scrollIntoView) label.scrollIntoView({ block: 'nearest', inline: 'nearest' });
    });
  });
  document.querySelectorAll('.pl-row .pl').forEach(function (card) {
    card.addEventListener('focus', function () { if (card.scrollIntoView) card.scrollIntoView({ block: 'nearest', inline: 'center' }); });
  });
})();
