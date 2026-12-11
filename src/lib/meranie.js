// Jediná lokálna voľba, bez identifikátora návštevníka a bez cookie.
export const klucVyluceniaMerania = 'bitoviny:vylucit-navstevnost';

export function nastavPrepinacMerania(prepinac, stavVylucenia, ulozisko = () => window.localStorage) {
  try {
    let vylucene = ulozisko().getItem(klucVyluceniaMerania) === '1';
    prepinac.checked = vylucene;
    prepinac.disabled = false;
    prepinac.addEventListener('change', () => {
      try {
        if (prepinac.checked) ulozisko().setItem(klucVyluceniaMerania, '1');
        else ulozisko().removeItem(klucVyluceniaMerania);
        vylucene = prepinac.checked;
        stavVylucenia.textContent = vylucene ? 'Vlastné návštevy sa nezapočítajú.' : 'Vlastné návštevy sa opäť započítavajú.';
      } catch {
        prepinac.checked = vylucene;
        stavVylucenia.textContent = 'Zmenu sa nepodarilo uložiť. Pôvodná voľba zostala nezmenená.';
      }
    });
  } catch {
    stavVylucenia.textContent = 'Tento prehliadač neumožňuje uložiť voľbu merania.';
  }
}
