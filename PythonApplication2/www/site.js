// ensure profile link present in header nav on every page
document.addEventListener('DOMContentLoaded', function(){
  try{
    var nav = document.querySelector('.site-header .nav');
    if(!nav) nav = document.querySelector('.nav');
    if(!nav) return;
    var exists = Array.from(nav.querySelectorAll('a')).some(a=>a.getAttribute('href') === 'profile.html');
    if(!exists){
      var a = document.createElement('a');
      a.href = 'profile.html';
      a.className = 'nav-profile';
      a.textContent = 'Личный кабинет';
      nav.appendChild(a);
    }
  }catch(e){console && console.error(e)}
});
