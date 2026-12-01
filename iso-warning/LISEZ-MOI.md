# ISO-WARNING

Firmwares proposés par ISO-WARNING manager. Un fichier par version, nommé
`iso-warning-<version>.bin` (exemple : `iso-warning-26.12.87.0.bin`). La
page propose la plus haute ; les autres fichiers de ce dossier sont ignorés.

Le `.bin` est le `firmware.bin` que produit la compilation pour l'ESP32-S3,
renommé (pas le chargeur ni les partitions). La page ne l'installe que sur
un module qui sait déjà se mettre à jour par l'USB ; un module plus ancien
se met à jour une fois par câble.

## Notes de version

À côté de chaque `.bin`, ses notes : `iso-warning-<version>.md`, même
version (exemple : `iso-warning-26.12.87.0.md`). On dépose les deux
ensemble.

- Avant une mise à jour, la page montre les notes de toutes les versions
  plus récentes que celle du module, jusqu'à celle qu'elle propose. Les
  notes d'une version couvrent donc tout ce qui a changé depuis la version
  publiée précédente.
- **Garder les `.md` des anciennes versions** quand on retire leur `.bin` :
  un module qui saute plusieurs versions doit voir toutes leurs notes.
- En français. Traductions facultatives : `iso-warning-<version>.en.md`,
  `iso-warning-<version>.nl.md` ; sans elles, la page montre le français.
- Seuls les titres (`## titre`), les puces `- `, les paragraphes et
  `**gras**` sont mis en forme ; tout le reste s'affiche tel quel. 8 Ko au
  plus.
- Sans notes, la page l'indique, et la mise à jour reste possible.
