# Harry Potter JdR — Lucius Ashcroft

Migration en cours. Ne pas reprendre le jeu depuis ce dépôt avant validation finale.

## Référentiel
Les 13 documents importés sont dans `campaign/`. `campaign/05_ETAT_ACTUEL.md` reste l'unique état actif (révision 40). Les futurs JSON ne deviennent autoritatifs qu'après validation explicite. Les PDF officiels restent dans la Bibliothèque ChatGPT.

## Routage
- Lire `campaign/00_INDEX.md`, puis `05_ETAT_ACTUEL.md`, `03_LUCIUS_ASHCROFT.md`, `04_CAMPAGNE.md`, le scénario actif et `09_CHRONIQUE_MJ.md` (confidentiel).
- Pour les Markdown, utiliser les chemins GitHub plutôt que les identifiants Bibliothèque. Les références PDF restent inchangées.
- Lire les fichiers volumineux par plages de lignes, notamment leurs dernières actualisations.
- Sauvegarder 05, 06 et 09 ensemble lorsque les outils le permettent; vérifier les contenus après écriture.
- Aucun événement joué ni règle modifiée pendant la migration.

## Avancement de la migration — 23 décembre 2026

Dernier contrôle CI confirmé : exécution 83, succès, commit 4fa6d9b. Raccord du registre candidat ajouté ensuite, validation CI en attente. Le raccord PNJ utilise désormais des identifiants compatibles avec le registre transactionnel.

| Chantier | État | Reste à faire |
|---|---|---|
| 1. Inventaire | Réalisé | Contrôle final des sources et références |
| 2. Mécaniques | Modules et tests existants | Audit exhaustif v1.12/04, dons, plafonds, apprentissages, intégration et confidentialité CLI |
| 3. État structuré | Candidat rev40, validation structurelle | Comparaison sémantique complète, champs inconnus, validation explicite |
| 4. PNJ | 29 références, 51 états individuels candidats, validation testée, registre candidat isolé (CI en attente), sélection d'initiatives, raccord transactionnel testé | compléter les états individuels, profils privés, conflits, objectifs, cohortes, prodiges et progression |
| 5. Temps et événements | Planning documentaire | Moteur chronologique, échéances conditionnelles, arrêt avant choix PJ, Quidditch, scénario annuel |
| 6. Sauvegarde | Transactions et test GitHub sur branche isolée | Intégration réelle bout en bout, reprise après interruption, validation des révisions, restauration et contrôle de confidentialité |
| 7. Interface MJ | CLI mécanique partielle | Interface unifiée de reprise, état, résolution, PNJ, avance, apprentissage, sauvegarde et audit |
| 8. Recette | Tests unitaires CI | Simulations isolées de sessions complètes, reprise sans double jet, fonctionnement Instant |
| 9. Bascule | Non autorisée | Audit final, validation utilisateur, instructions projet, archivage des anciennes sources |

## Organisation technique
- `engine/` : mécaniques, journal de jets, opérations idempotentes, transactions, validation et modèles PNJ.
- `tests/` : tests Python exécutés par GitHub Actions.
- `campaign/state_candidate.json` : candidat non autoritatif, issu de la révision 40.
- `campaign/npc_reference_candidate.json` : références historiques uniquement, aucune présence ou valeur active implicite.
- `campaign/private/npc_active_candidate.json` : 51 identités attestées, sans activation ni profondeur déduite.
- `campaign/private/` : registres privés des nouvelles opérations et des jets, sans reconstruction fictive du passé.
- `docs/SAUVEGARDE.md` : protocole transactionnel.
- Branche `test-sauvegarde-atomique` : simulation isolée, pas de fusion des données fictives.

## Priorités suivantes
1. Importer les états individuels attestés et les données privées sans les exposer.
2. Implémenter les cohortes et transitions selon A7 et les probabilités de prodiges déjà validées.
3. Construire le moteur temporel et ses arrêts obligatoires.
4. Achever l'audit mécanique et sémantique, puis intégrer la persistance et l'interface MJ.
5. Recette isolée, validation utilisateur et bascule seulement après succès.

Aucune progression fictive, aucun résultat ancien rejoué, aucune nouvelle règle pendant ces travaux. Le dépôt privé ne dispense pas de séparer les sorties publiques des données MJ. Ne pas considérer un test unitaire réussi comme une validation de la campagne complète.
