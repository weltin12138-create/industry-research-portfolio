import {mountHero} from './hero/index.jsx';
import {mountAlbum} from './album/index.jsx';
import {mountFlips} from './flip/index.jsx';

// The HTML is the product. Enhance each island independently after it exists.
function boot() {
  for (const [name, mount] of [['hero',mountHero],['album',mountAlbum],['reports',mountFlips]]) {
    try { mount(); } catch (error) { console.warn('Weltin Research: '+name+' enhancement unavailable.', error); }
  }
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded',boot,{once:true});
else boot();
