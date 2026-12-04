# Data en bronnen

Terug naar de [projectpagina](../README.md).

## Welke gegevens nodig zijn

De tools gebruiken alleen gegevens van de instelling zelf, uit het studentinformatiesysteem. Er komen nu geen gegevens van buiten bij. Of generieke gegevens het model beter maken, onderzoeken we: zie [Waar we heen willen](richting.md).

| Groep | Voorbeelden |
|---|---|
| Aanmelding | Aantal aanmeldingen, aanmelding voor één opleiding, aanmelding vóór 1 april |
| Vooropleiding | Niveau (vmbo-bb tot en met vwo) en richting |
| Verzuim | Geoorloofd en ongeoorloofd, week 1 tot en met 10 |
| Persoonskenmerken | Leeftijd, geslacht |
| Eigen gegevens | Bijvoorbeeld reistijd |

Nodig zijn twee sets:

- **Eerdere jaren**, met per student of die is uitgevallen. Hiervan leert het model.
- **Het huidige jaar**. Hiervoor maakt het model de ranglijst.

Gebruik alleen gegevens die bekend zijn op het moment dat je uitnodigt. Nodig je in week 10 uit, dan hoort verzuim uit week 11 er niet in.

## Gegevens klaarzetten

- [Variabelenlijst](https://github.com/cedanl/Uitnodigingsregel/blob/main/docs/Variabelen_Definities_v4.xlsx): de definities van de gebruikelijke gegevens.
- [SQL-scripts voor de datapreparatie](https://github.com/cedanl/Uitnodigingsregel_datapreparatie) voor de export uit het studentinformatiesysteem, per systeem. Staat jouw systeem er niet bij? Voeg je eigen scripts toe met een pull request, of meld het als issue.
- [Je data aanleveren](https://cedanl.github.io/Uitnodigingsregel/data-aanleveren/): welke bestanden en kolommen de app verwacht.
- [Gedeelde variabelen](https://github.com/cedanl/uitnodigingsregel-benchmark#gedeelde-variabelen): de lijst waarmee de benchmark uitkomsten van instellingen vergelijkbaar maakt.

## Meer over de methode

- [Proefschrift van Irene Eegdeman](https://research.vu.nl/en/publications/enhancing-study-success-in-dutch-vocational-education): de wetenschappelijke basis.
- [Studentenuitval voorkomen door verklaren en voorspellen](https://www.onderwijskennis.nl/kennisbank/studentenuitval-voorkomen-door-verklaren-en-voorspellen) op onderwijskennis.nl.
- [Praatplaat van de methode](https://datagedrevenonderzoekmbo.nl/wp-content/uploads/2023/09/Praatplaat-Methode-EegdemanV2-1-scaled.jpg): de methode in één beeld.
- [Presentatie MBO Digitaal](https://datagedrevenonderzoekmbo.nl/wp-content/uploads/2023/09/Presentatie-MBO-Digitaal.pdf): resultaten, lessen en tips uit de eerste jaren.
- [Wat is de Uitnodigingsregel](https://datagedrevenonderzoekmbo.nl/wat-is-de-uitnodigingsregel/) en de [Toolkit Uitnodigingsregel](https://datagedrevenonderzoekmbo.nl/toolkit-uitnodigingsregel/).
- [Evaluatie van de praktijkpilots](https://datagedrevenonderzoekmbo.nl/themas/uitnodigingsregel/evaluatie-van-de-eerste-praktijkpilot-voor-de-uitnodigingsregel/).
