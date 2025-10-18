document.addEventListener('DOMContentLoaded', function(){
  // Reveal subtitle field when title input is focused or clicked
  const title = document.getElementById('title');
  const subtitleField = document.querySelector('.subtitle-field');

  if(title && subtitleField){
    const showSubtitle = ()=>{
      subtitleField.classList.remove('hidden');
      // allow CSS transition to play
      setTimeout(()=> subtitleField.classList.add('visible'), 10);
    };

    title.addEventListener('focus', showSubtitle);
    title.addEventListener('click', showSubtitle);
  }

  // small: keyboard accessibility to toggle subtitle via Enter on title when empty
  if(title){
    title.addEventListener('keydown', (e)=>{
      if(e.key === 'Enter'){
        e.preventDefault();
        title.blur();
        title.focus();
      }
    })
  }
});
