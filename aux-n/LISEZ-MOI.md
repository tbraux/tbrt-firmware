# AUX-N

Firmwares proposés par AUX-N manager. Un fichier par version, nommé
`aux-n-<version>.hex` (exemple : `aux-n-26.10.64.49.hex`). La page propose
la plus haute ; les autres fichiers de ce dossier sont ignorés.

Le `.hex` est celui que produit la compilation :
`products/aux-n/.pio/build/teensy40/firmware.hex`, renommé.

## Notes de version

À côté de chaque `.hex`, ses notes : `aux-n-<version>.md`, même version
(exemple : `aux-n-26.11.68.6.md`). On dépose les deux ensemble.

- Avant une mise à jour, la page montre les notes de toutes les versions
  plus récentes que celle du boîtier, jusqu'à celle qu'elle propose. Les
  notes d'une version couvrent donc tout ce qui a changé depuis la version
  publiée précédente.
- **Garder les `.md` des anciennes versions** quand on retire leur `.hex` :
  un boîtier qui saute plusieurs versions doit voir toutes leurs notes.
- En français. Seuls `## titre`, les puces `- `, les paragraphes et
  `**gras**` sont mis en forme ; tout le reste s'affiche tel quel. 8 Ko au
  plus.
- Sans notes, la page l'indique, et la mise à jour reste possible.
