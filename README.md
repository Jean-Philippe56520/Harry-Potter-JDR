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

## Avancement de la migration — 24 décembre 2026

Dernier contrôle CI confirmé : 51478363595, succès sur e449ccf. Test distant GPT/Python : exécution 51457930788, succès sur test-gpt-runtime (734255f). Le raccord PNJ utilise désormais des identifiants compatibles avec le registre transactionnel.

| Chantier | État | Reste à faire |
|---|---|---|
| 1. Inventaire | Réalisé | Contrôle final des sources et références |
| 2. Mécaniques | Modules et tests existants | Audit ciblé v1.12/04 des mécaniques utilisées, intégration et confidentialité CLI |
| 3. État structuré | Candidat rev40, validation structurelle | Comparaison sémantique complète, champs inconnus, validation explicite |
| 4. PNJ | 29 références, 57 états individuels candidats, validation testée, registre candidat isolé (CI réussie), sélection d'initiatives, raccord transactionnel testé | cohortes, transitions scolaires et prodiges développés et testés ; progression PNJ et préparation transactionnelle développées ; double application testée ; sécuriser la mise à jour structurée des fiches et les périodes, puis consolider les profils privés |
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
- `campaign/private/npc_active_candidate.json` : 57 identités attestées, sans activation ni profondeur déduite.
- `campaign/private/` : registres privés des nouvelles opérations et des jets, sans reconstruction fictive du passé.
- `docs/SAUVEGARDE.md` : protocole transactionnel.
- Branche `test-sauvegarde-atomique` : simulation isolée, pas de fusion des données fictives.

## Priorités suivantes — architecture minimale
1. Interface CLI réutilisable validée sur test-gpt-runtime : déclenchement par runtime/request.json, run 51458766856 réussi (02d0560), résultat JSON récupéré sans modification du code. Temps runner-résultat 2,17 s ; latence totale à mesurer.
2. Faisabilité de la persistance validée sur test-gpt-runtime : runs 51459101070 et 51459256610 réussis, même résultat sans nouveau jet ; run 51459387346 rejeté comme attendu pour révision obsolète, registre intact. Intégration campagne et tests de concurrence restent à faire.
3. PNJ : consolidation technique réalisée, audit et activation différés. Index privé de 16 entrées créé et vérifié (efe2d12), non autoritatif. 11 rattachements de continuité et cinq identités supplémentaires intégrés ; initiatives attestées conservées comme faits en attente, non exécutables. Cohortes, transitions scolaires et prodiges développés et testés. Progression PNJ : tests enregistrés (02b4a13), raccord de préparation transactionnelle (e56e444), CI 99 réussie. Test d'intégration de la double attribution ajouté (8687d77), CI 100 réussie. Préparation de copie de fiche privée ajoutée (0fb925e), tests (39419a8), CI 102 réussie. Préparation atomique de fiche individuelle privée (d07f987), test (251ce3e), CI 104 réussie. Publication Git isolée manuelle (0b4fd88), puis transaction générée par Python sur test-npc-runtime (workflow 51466765684 réussi). Rejeu distant validé (51466967617, 8dad266), aucun nouveau jet ni double application. Validateur chronologique développé (82868b3), tests réussis (ecbf5d4). Point d'entrée transactionnel contrôlé par calendrier ajouté (55abb98), tests d'intégration réussis (4ba75a0, CI 51467283510). Deux calendriers officiels lus intégralement ; semaines XP 16/31/46 concordantes, référence non autoritative dans campaign/school_calendar_reference.json. Projection des semaines depuis la rentrée attestée du 1er septembre 1983 enregistrée ; CI 51467790281 réussie. Point d'entrée campagne ajouté (8596154), test de refus des périodes ouvertes (ba831a9), écritures vérifiées. CI 51468192646 réussie. Dates projetées non autoritatives ; chargeur des clôtures attestées développé (174b9c0), raccord PJ/PNJ (5db32fe), tests d'intégration (b1dd843) réussis. Vérification des extraits documentaires ajoutée (ef6e5c3), raccord obligatoire aux fonctions attestées (853ac83), tests (d64e94e) réussis. Chargeur des cinq fichiers au même SHA développé (d943f59), test ajouté (93e1189). Raccord du chargeur aux fonctions de progression (2607f86), test (197ef24) réussi. L'interprétation des preuves et le routage obligatoire dans l'interface MJ unifiée restent à intégrer. La CLI mécanique ne doit pas servir directement aux progressions de campagne. Registre candidat enrichi de 13 faits attestés (708129f), 57 profils et 189 faits au total. Les 13 extraits structurés ont été vérifiés ; validateur (1a0cf3b) et test (5a8b24f) réussis. Audit de localisation des 176 références historiques : 23 références de ligne non vides, 153 références de section retrouvées, 0 non résolues. 153 faits de section rapprochés exactement des tableaux et convertis en extraits (6c7b715). Sur les 23 références de ligne, 18 valeurs textuelles retrouvées littéralement ; 5 nécessitent un rapprochement manuel. Les 23 références de ligne ont été harmonisées (fd6274b, 2080da5), validateur étendu à la chronique (cbdcd07), test réussi (f4946b9). Les 189 faits disposent d'extraits. Aucune activation. Raccord transactionnel des initiatives (7809625), test de rejeu (e58c567) réussi. Chargeur actif au même SHA (451f477), raccord initiatives (b49f4ed), test réussi (6698bc5). Transitions A7 : clôture documentée (60a8129), transaction unique (6af8d7c), tests réussis (6a63a5d). Fougue au début attesté du scénario suivant (37ba712), tests réussis (5843411). Transaction de fougue unique (1abcf38), test réussi (4516385). Cohérence documentaire de la fougue vérifiée (a6208cf, 31eaa12). Contrôle croisé des promotions raccordé (b7b0397), tests réussis (b8fcd48). Audit A7 complet restant. Aucune activation avant audit.
4. Adaptateur planning candidat ajouté (7930b19), test de non-mutation ajouté (e170818), CI 51474100754 réussie. Priorité des arrêts simultanés (64d7dd3, d9aca23), CI 51474545522 réussie. Références calendrier et Quidditch raccordées en lecture seule (88c7145), test sur données candidates (897462e), CI 51474763971 réussie. Cours et clubs : raccord partiel (1bf42c58), CI 51475263700 réussie ; tests spécifiques (be550e1), CI 51475391332 réussie. Participations scolaires déplacées dans le candidat structuré ; moteur générique, test de non-mutation ajouté, CI 51476271732 réussie. Horaires ordinaires non attestés, MMM à reconfirmer, duel non admis. Aucune clôture ni match automatique. Les créneaux habituels et échéances planifiées à heure précise sont proposés avec arrêt conservateur ; conditions et dates imprécises restent en attente. Raccord des autres domaines et arbitrage des arrêts encore nécessaires. Moteur temporel initial développé (c5ee8b7), tests réussis (0ae9d42). Créneaux d’apprentissage associés aux pistes structurées, minutes disponibles sans progression ni jet, Ancrage dominical inclus dans Wren ; tests ajoutés, CI 51476647135 réussie (526cdc0). Reste à compléter : horaires attestés des cours, passerelle de résolution des apprentissages ajoutée (registre existant, durée, validation MJ explicite, arrêt fougue, rejeu testé ; CI 51477195388 réussie (912ece8)). Application documentaire transactionnelle ajoutée : résultat vérifié contre le jet conservé, remplacement explicite d’un extrait unique, journal et chronique append-only, marquage conjoint, test de rejeu ; CI 51477623047 réussie (eaa2cf4). Restent le raccord des heures attestées sans jet, des échéances et des arrêts dans la CLI. Le MJ valide les prérequis et conséquences selon les sources officielles, puis utilise la transaction existante ; aucune automatisation exhaustive par domaine requise. Les événements scolaires, initiatives et matchs sont arbitrés par le MJ avec les mécaniques existantes, sans résultat automatique.
5. Achever l'audit ciblé des mécaniques utilisées v1.12/A1-A7 et la comparaison sémantique de la révision 40.
6. Intégrer les commandes MJ et les sauvegardes campagne, puis recette isolée de sessions complètes, reprise après interruption, concurrence, confidentialité, latence totale et fonctionnement Instant.
7. Validation utilisateur explicite, instructions projet et bascule.

Test de faisabilité : le workflow isolé a exécuté les modules réels ledger/checks et renvoyé un résultat JSON lu par GPT ; rejeu après sérialisation sans nouveau jet confirmé. La persistance entre runs est validée sur données fictives ; la latence totale et l'intégration campagne restent à valider. Aucun serveur, base externe ou interface graphique tant qu'un besoin démontré ne le justifie. Regrouper les mécaniques indépendantes lorsque possible, sans franchir une décision du joueur.

Aucune progression fictive, aucun résultat ancien rejoué, aucune nouvelle règle pendant ces travaux. Le dépôt privé ne dispense pas de séparer les sorties publiques des données MJ. Ne pas considérer un test unitaire réussi comme une validation de la campagne complète.

## Critères de finalisation (recentrage validé)
Python garantit les calculs, tirages, compteurs, chronologie et transactions ; GPT conserve l'interprétation réglementaire, les prérequis, les conséquences contextuelles et la narration. Réutiliser les modules existants ; ne créer de module que pour un manque bloquant démontré en recette.
Ordre restant : (1) raccord temporel minimal, (2) audit des règles utilisées et comparaison rev40, (3) interface MJ unifiée et sauvegarde, (4) recette de sessions isolées avec rejeu, interruption, concurrence et confidentialité, (5) validation explicite avant bascule. Aucun horaire ni résultat manquant inventé. Les heures sans jet sont documentées et comptées uniquement après validation MJ. Les lacunes non bloquantes sont consignées, pas transformées en nouveaux chantiers.

Raccord temporel : action JSON `plan_window` ajoutée, sérialisation des arrêts et événements confirmés, test de lecture sans tirage ajouté. CI 51478255369 réussie. Les données fournies restent candidates ; aucune avance automatique.

Heures sans jet : préparation transactionnelle sur créneau attesté, durée bornée, identifiant partagé avec les tentatives pour éviter un double crédit, registre de dés inchangé. Le MJ fournit la modification documentaire validée ; aucun gain automatique. Test ajouté, CI 51478363595 réussie.

Le raccord temporel minimal est terminé au niveau des modules et tests unitaires. Les échéances conditionnelles restent arbitrées par le MJ ; intégration complète à vérifier en recette. Prochaine priorité : audit ciblé v1.12/A1-A7 et comparaison sémantique rev40.

Confidentialité : sortie CLI complète exclusivement MJ ; champ public_result filtré (jets secrets et planification exclus). Test de séparation ajouté, CI 51479335443 réussie. Les conséquences documentaires doivent être explicitement publiques dans 05/06 ; détails privés uniquement en 09. Recette de bout en bout encore requise.

Séparation documentaire des apprentissages : consequences désigne uniquement les faits publics validés par le MJ ; private_consequences est ajouté exclusivement à 09. Les jets secrets sont refusés par la passerelle publique d'application. Test de non-divulgation ajouté ; CI 51479722460 réussie. Le MJ reste responsable de la classification des textes libres. Aucun document de campagne modifié.

Confidentialité : tests CLI avec rechargement et rejeu des registres, filtrage public et séparation documentaire validés par CI 51479722460 sur 2ee0ee7. Chantier mécanique ciblé terminé ; contrôle de restitution GPT en session isolée maintenu dans la recette globale. Prochaine priorité : délégation de fougue A6, puis contrôle annuel A7. Aucune activation de campagne.
