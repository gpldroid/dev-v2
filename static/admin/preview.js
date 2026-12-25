(function () {
  'use strict';

  var createElement = window.h || (window.React && window.React.createElement);
  if (!window.CMS || typeof createElement !== 'function') {
    return;
  }

  var h = createElement;
  var collectionNames = [
    'blog_articles',
    'ai_articles',
    'digital_marketing_articles',
    'productivity_articles',
    'guides',
    'services',
    'platforms',
    'site_pages',
    'tools',
    'books',
    'site_indexes'
  ];

  function readValue(entry, key) {
    if (!entry || typeof entry.getIn !== 'function') {
      return '';
    }
    var value = entry.getIn(['data', key]);
    return value == null ? '' : value;
  }

  function toText(value) {
    if (value && typeof value.toJS === 'function') {
      value = value.toJS();
    }
    if (Array.isArray(value)) {
      return value.join('، ');
    }
    return value == null ? '' : String(value);
  }

  function Preview(props) {
    var entry = props.entry;
    var title = toText(readValue(entry, 'title')) || 'عنوان المحتوى';
    var description = toText(readValue(entry, 'description'));
    var date = toText(readValue(entry, 'date'));
    var categories = toText(readValue(entry, 'categories'));
    var image = readValue(entry, 'image') || readValue(entry, 'cover');
    var imageAlt = toText(readValue(entry, 'image_alt') || readValue(entry, 'cover_alt')) || title;
    var imageUrl = image && typeof props.getAsset === 'function' ? props.getAsset(image) : image;
    var body = typeof props.widgetFor === 'function' ? props.widgetFor('body') : null;

    return h('main', { className: 'cms-preview', dir: 'rtl' },
      h('article', { className: 'cms-preview__article' },
        h('header', { className: 'cms-preview__header' },
          h('p', { className: 'cms-preview__eyebrow' }, 'معاينة المحتوى · Larache Web Dev'),
          h('h1', null, title),
          imageUrl ? h('img', { className: 'cms-preview__cover', src: String(imageUrl), alt: imageAlt, loading: 'lazy' }) : null,
          description ? h('p', { className: 'cms-preview__description' }, description) : null,
          h('div', { className: 'cms-preview__meta' },
            date ? h('time', null, date) : null,
            categories ? h('span', null, categories) : null
          )
        ),
        h('div', { className: 'cms-preview__body' }, body || h('p', null, 'ابدأ كتابة المحتوى لمعاينته هنا.'))
      )
    );
  }

  CMS.registerPreviewStyle('/admin/preview.css');
  collectionNames.forEach(function (name) {
    CMS.registerPreviewTemplate(name, Preview);
  });
})();
