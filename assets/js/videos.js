(()=>{
  'use strict';

  const grid=document.getElementById('videoLibraryGrid');
  const search=document.getElementById('videoSearch');
  const category=document.getElementById('videoCategory');
  const count=document.getElementById('videoLibraryCount');
  const empty=document.getElementById('videoLibraryNoResults');

  if(!grid||!search||!category||!count||!empty)return;

  const cards=Array.from(grid.querySelectorAll('[data-video-card]'));
  const normalize=value=>String(value||'')
    .normalize('NFKC')
    .toLocaleLowerCase('ar')
    .replace(/\s+/g,' ')
    .trim();

  const filterVideos=()=>{
    const query=normalize(search.value);
    const selectedCategory=category.value;
    let visible=0;

    cards.forEach(card=>{
      const matchesQuery=!query||normalize(card.dataset.videoSearch+' '+card.textContent).includes(query);
      const matchesCategory=!selectedCategory||card.dataset.videoSection===selectedCategory;
      const isVisible=matchesQuery&&matchesCategory;

      card.hidden=!isVisible;
      if(isVisible)visible++;
    });

    count.textContent='عرض '+visible+' من '+cards.length+' فيديوهات';
    empty.hidden=visible!==0;
  };

  search.addEventListener('input',filterVideos);
  category.addEventListener('change',filterVideos);
  filterVideos();
})();
