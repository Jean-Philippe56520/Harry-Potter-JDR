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

Dernier contrôle CI confirmé : 51482461438, succès sur 47da398. Test distant GPT/Python : exécution 51457930788, succès sur test-gpt-runtime (734255f). Le raccord PNJ utilise désormais des identifiants compatibles avec le registre transactionnel.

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

A6 : garde de decision avant tirage ajoutee au module fougue et a la passerelle apprentissage. Delegation uniquement en acceleration, reserve 4-5, enjeu important non risque, choix explicite. Le jet avec depense reutilise l'action fougue et son identifiant de tentative ; rejeu sans nouveau de. Tests ajoutes, CI a confirmer. Reste le raccord du choix brut/inverse et de l'application documentaire de la reserve avant validation A6. Aucun changement de campagne.

A6 : CI 51480620111 reussie. Application du jet de fougue raccordee au registre existant : choix explicite brut/inverse apres tirage persiste, verification reserve avant/apres, trace de l'aggravation et interdiction de double application. Tests ajoutes, CI a confirmer. Le MJ valide les consequences contextuelles et ne lance pas une autre action tant que la depense n'est pas appliquee. Aucun changement de campagne.

A7 : contrôle des omissions de membres connus dans les tableaux actifs ajouté à la transaction annuelle. Toute disparition d'un élève poursuivant sa scolarité exige une décision explicite du MJ (identité normalisée), sans imposer le maintien dans une équipe ou un rang. Test de régression ajouté ; CI à confirmer. Restent croissance, allocations et contrôle sportif transversal. Aucun changement de campagne.

A7 : CI 51481328486 réussie. Croissance annuelle des caractéristiques de base intégrée à la promotion des élèves dont les huit caractéristiques sont établies : +1 FOR/CON/TAI jusqu'à la clôture de cinquième année, PV maximum arrondis au supérieur, bonus de dommages selon la table officielle, idée et chance recalculées sans modification des bases. Aucun soin automatique, aucun dé. Sources Geek-It v1.12 §7.1, §22.1.2 et étape 3 de création. Les données partielles restent inconnues ; le MJ doit reporter les résultats dans les documents et traiter les cas particuliers. Tests ajoutés, CI à confirmer. Restent allocations et contrôle sportif transversal.

A7 : CI 51481527911 réussie. Validation des allocations de fin d'année ajoutée à progression.py (§25.2) : budget acquis attesté, choix explicite, compétences non scolaires éligibles, plafonds, coût de 5 pour nouvelle connaissance/langue, solde non dépensé. Calcul des plafonds évolutifs (§22.2.5) ajouté. Le MJ vérifie les catégories, les nouvelles connaissances et les sources du budget ; aucun crédit ni dé automatique. Tests ajoutés, CI à confirmer. Application documentaire et anti-double crédit à vérifier en recette. Reste contrôle sportif transversal.

A7 : CI 51481865315 réussie. Préparation sportive ajoutée dans school_transition.py : clôture et rentrée attestées, archivage par copie des anciens compteurs et résultats, quatre équipes de 7 titulaires et 3 réservistes avec capitaine, six paires distinctes, Coupe à zéro et aucun résultat nouveau. Les disponibilités et choix de composition restent validés par le MJ. Tests ajoutés, CI à confirmer. Reste recette transactionnelle transversale A7 (dont allocations et archivage effectif), puis interface MJ.

A7 : CI 51482054262 réussie. Transaction de rentrée ajoutée : promotion annuelle préalablement enregistrée, allocation validée, archive sportive dans le registre d'opérations, remise à zéro de fougue attestée, marqueurs uniques. Test transversal fictif et refus de rejeu. CI à confirmer. Le MJ reste responsable du report exact des allocations et résultats sportifs dans les documents actifs. Prochaine priorité après CI : interface MJ unifiée et recette globale.

A7 : CI 51482461438 réussie sur 47da398. Recette transactionnelle transversale validée sur données fictives. Priorité suivante : interface MJ unifiée, puis recette isolée globale. Le report documentaire sémantique reste sous responsabilité MJ. Aucune bascule autorisée.

Interface MJ : raccord run_transaction dans session.py (910d3b5), test de chargement, publication, reprise, double application et conflit (56e2c3b). CI 51482903880 réussie. Prochaine priorité : recette réelle isolée et contrôle de confidentialité, puis validation finale. Aucun changement de campagne.

Recette distante : CI 51483405888 réussie sur 1d42b80, branche test-recette-finale, tête finale b7d63f6f30237bdbee7b6d7252e33b2fac45adfb. Trois transactions Git réelles, rejeu identique, double application refusée, révision obsolète refusée, filtrage secret validé. Durée des transactions 5,15 s (hors attente du runner et échanges GPT). Main vérifiée à 44354a9cb9f876b11ee068b6c43efc4234922600 avant consolidation. Restent la recette de restitution MJ en Instant, le routage opérationnel du runtime et la validation explicite. Ne pas fusionner la branche de recette.

Raccord runtime : workflow JSON transactionnel isolé e679b33, requête de recette f4e5671. Actions check/roll uniquement pour cette recette, classification explicite, refus de révision obsolète, résultat public filtré. CI à contrôler avant extension aux autres commandes et activation. Aucune fusion des données de recette.

Raccord JSON : CI 51483738044 réussie, résultat public récupéré (test fictif seuil 50, jet 87, échec), transaction 1,60 s, sauvegarde 83ea525 vérifiée à distance. Rejeu par modification de format JSON déclenché, résultat à comparer. Aucun changement de campagne.

Rejeu JSON : CI 51483857192 réussie, résultat identique (87/50), transaction 1,62 s, sauvegarde a6c8d04. Registre de jets strictement identique. Restent extension du routage, latence totale et validation finale.

Extension runtime isolé : 14 actions générales autorisées, dont sorts, opposition, résistance, initiative, dégâts et récupération. Les actions apprentissage, fougue et progression restent exclues du routage générique pour préserver leurs passerelles. Test opposition déclenché ; CI à confirmer. Aucune activation sur main.

CI opposition 51484127643 réussie, sauvegarde b2cdee3, transaction 2,25 s. Routage isolé learning (dont décision fougue) et progression attestée ajouté, sortie privée par défaut. Recette spécifique encore requise, notamment application des conséquences. Aucun changement de campagne.

Runtime isolé : modes learning_apply et study_hours raccordés aux fonctions existantes, recette learning fictive déclenchée. CI et application distante à confirmer. Principe : aucune liste fermée d'actions narratives, aucun scénario ni comportement PNJ prédéterminé par le moteur ; les garde-fous portent sur les mécaniques et la persistance. Aucun changement de campagne.

Recette learning : CI 51484387337 réussie, sauvegarde 9383d1f, 1,93 s, public_result null. Application fictive déclenchée avec marqueur privé distinct, contrôle de persistance et confidentialité à suivre. Aucun changement de campagne.

Recette learning_apply : CI 51484488171 réussie sur 87889ca ; sauvegarde 6974bfe contrôlée par diff GitHub. Jet initial conservé, registre de dés inchangé, opération appliquée, 05 modifié et 06/09 append-only sur branche fictive uniquement. Marqueur privé exclusivement en 09, sortie publique null. Transaction 2,11 s. Prochaine recette : study_hours puis routage des applications générales et de la fougue, audit sémantique rev40 et validation finale. Aucune bascule.

Recette study_hours : CI 51485009840 réussie, sauvegarde 2f8072e, 60 min sans jet, registre de dés inchangé, confidentialité contrôlée, 2,31 s. Rejeu b439516 : CI 51485171537 en échec attendu, double crédit refusé, aucun commit de sauvegarde. Correction de restitution de l'identifiant canonique learning-/study_hours sur branche isolée (1df6868), nouvelle recette cafb31220256283dde2180dd687559e1d0b248fd à contrôler. Restent applications générales, fougue, audit sémantique et validation finale. Aucune bascule.

Correctif identifiant : CI 51485415215 réussie sur cafb312, identifiant canonique learning-routine-1983-10-12-0 restitué, sauvegarde 4d4927f, sortie publique null, 2,18 s. Prochaine étape : raccorder prepare_application existant au runtime isolé avec validation des conséquences et confidentialité, puis fougue. Aucune bascule.

Application générale publique : raccord prepare_application sur branche isolée 581ec53, signature de la requête persistée contrôlée, conséquences explicites, extrait unique, séparation journal/chronique. Application secrète exclue de cette passerelle publique. Recette 027035bd0ba923b3cda3cf1852da07b0e419a590 déclenchée, CI et diff à contrôler avant fougue. Aucun changement de campagne.

Recette general_apply : CI 51485656276 réussie sur 027035b, sauvegarde c7466ed, identifiant correct, sortie publique null, 1,61 s. Diff contrôlé : 05/06/09 et registre des opérations uniquement, aucun nouveau jet, marqueur privé exclusivement en 09. Restent rejet du double apply en recette distante, opérations confidentielles, fougue, audit et validation finale. Aucune bascule.

Recette double general_apply : CI 51485897023 sur 1357b82 en échec attendu (Operation deja appliquee). Comparaison GitHub identique, aucun commit de sauvegarde ni modification des registres. Prochaine étape : opérations confidentielles et fougue, puis audit final. Aucune bascule.

Recette confidentielle : CI 51486072993 réussie (bd2132c, résolution, 1,93 s), puis CI 51486166023 réussie (266dfb5, application, 2,04 s). Sauvegarde 2600033, sortie publique null, diff limité à 09 et au registre des opérations, aucun nouveau jet. Prochaine étape : fougue, audit et validation finale. Aucune bascule.

Recette fougue apprentissage : CI 51486706519 réussie sur a6f86ac, sauvegarde 0e7e4a9, réserve fictive 1/5 vers 0/5, registre des jets inchangé, sortie publique null, 2,07 s. Rejeu 3219e12 déclenché pour vérifier le refus de double application. Restent contrôle CI, raccord fougue hors apprentissage, audit et validation finale. Aucune bascule.

Double application fougue apprentissage : CI 51486802200 en échec attendu (Missing, mismatched or applied learning operation), branche identique à 3219e12, aucun commit ni nouveau jet. Prochaine étape : raccord fougue hors apprentissage. Aucune bascule.

Passerelle fougue ordinaire publique : engine/campaign_fougue.py (a0931b8), CI générale 51487789291 réussie. Tests ciblés ajoutés (d8c2238), relecture vérifiée, CI ciblée à confirmer. Restent raccord runtime, initiative, recette distante et audit final. Aucune bascule.

Tests fougue ordinaire d8c2238 : CI 51487880233 réussie. Passerelle copiée sur branche isolée d50b95d, runtime raccordé 1815d5a (fougue et fougue_apply), relectures conformes. Recette distante à déclencher avec réserve fictive suffisante, puis contrôle de rejeu, initiative et audit final. Aucune bascule.

Recette fougue ordinaire : CI 51488130606 résolution réussie (1,68 s), CI 51488227863 application réussie (2,04 s), sauvegarde 3d208e0, réserve fictive 1/5 vers 0/5, jet inversé 06/50, registre des jets inchangé. Double application déclenchée 948d462f378f81d4835edd0c206333339bf72d65. Restent confirmation du rejet, initiative, audit final. Aucune bascule.

Double application fougue ordinaire : CI 51488320567 en échec attendu, branche isolée identique à 948d462, aucun commit de sauvegarde. Prochaine étape : initiative avec rattachement au jet initial et consommation transactionnelle, puis audit final. Aucune bascule.

Initiative fougue : passerelle transactionnelle 38b82cd, tests de reprise, autorisation, consommation et double application f6620d64, relectures conformes. CI ciblée à confirmer, puis raccord runtime isolé et audit final. Aucune bascule.

Initiative fougue : CI 51488626271 réussie sur f6620d64. Passerelle copiée sur branche isolée 40ae6ad, modes initiative_fougue et initiative_fougue_apply raccordés 77e2a6b, relectures conformes. Recette distante à déclencher avec réserve fictive et initiative initiale persistée, puis audit final. Aucune bascule.

Recette initiative : opposition fictive résiduelle clôturée (CI 51488911701, sauvegarde 755eccd), aucune opération en attente avant test. Réserve fictive 1/5 préparée ef9de35. Initiative initiale déclenchée c744e2d912dde25e555bbc280f49ba0ce8edb48c ; contrôler CI puis relance fougue et application atomique. Audit final : consolider les deux passerelles de fougue ordinaire, vérifier les référentiels officiels et structurer les données mécaniques utiles avec références de pages, sans inventer ni recopier inutilement les PDF. Aucune bascule.

Initiative initiale : CI 51489040043 réussie, sauvegarde 0906416 vérifiée, d6=6, score 18, 2,27 s. Relance fictive autorisée déclenchée 63b74c82718141fdde53c74882b267582026e24b ; vérifier CI puis application atomique des deux opérations. Aucune bascule.

Relance initiative : CI 51489156197 réussie, sauvegarde a4547f8c80a822412050747151dab6f6b02ec847 vérifiée, d6=4, score 18, bonus +2 contrôlé, 1.84 s. Application atomique fictive déclenchée ba0ad6fda1ae0a71c9a4f085aa612c676ebbd374. Vérifier CI, réserve et deux opérations appliquées, registre des jets inchangé, puis rejet du rejeu. Aucune bascule.

Application initiative : CI 51489260689 réussie, sauvegarde cac81db4d6ee3bb5f80aadbb82e2f7cf4bb554b5 vérifiée, deux opérations appliquées, réserve fictive 0/5, registre des jets inchangé, 2.69 s. Double application déclenchée f52bf547ee8959f0a35be2be93243cc1a8ca7531 ; vérifier rejet et absence de sauvegarde, puis consolidation fougue ordinaire. Aucune bascule.

Double application initiative : CI 51489356624 en échec attendu (Pending public initiative required), branche identique à f52bf54, aucune sauvegarde supplémentaire. Reste consolidation des passerelles fougue ordinaire, audit des gardes et référentiels, validation finale. Aucune bascule.

Consolidation fougue ordinaire : passerelle unique session.py, adaptateur compatible 68c4de8 et tests adaptés 2d5d507, relectures conformes. CI à confirmer avant raccord isolé, audit des gardes et référentiels. Aucune bascule.

CI consolidation 51490278881 réussie sur 2d5d507. Session et adaptateur synchronisés sur test-recette-finale (95c2f94, 1f4146e), relectures conformes. Test distant de la passerelle consolidée et audit des gardes restent nécessaires. Le fichier de tests ciblés est absent de la branche isolée ; tests main validés. Aucune bascule.

Recette distante fougue consolidée : réserve fictive préparée 66ec592, résolution déclenchée e1e3eaafd5d83aea2e31821bd44bdc65a83f7f7b, requête relue conforme. Contrôler CI et sauvegarde avant application, puis audit des gardes. Aucune bascule.

Recette consolidée : CI 51490561989 réussie, sauvegarde 446371a vérifiée, jet fictif 10/inversé 01, 1,65 s. Application avec inversion déclenchée 1b0d22bb6adb3c17c856aed21e02da112788f88f, requête relue conforme. Vérifier CI, réserve, registre inchangé et rejet du double apply avant audit final. Aucune bascule.

Application consolidée : CI 51490825545 réussie, sauvegarde 2e10847 vérifiée, réussite critique fictive 01/50, réserve 0/5, registre des jets inchangé (diff limité à 05/06/09 et operations.json), 2,18 s. Double application déclenchée f1d4bb29ae2f510ac7e274b3407cfb790ffc2387, écriture vérifiée. Contrôler rejet avant audit des gardes et référentiels. Aucune bascule.

Double application consolidée : CI 51490962235 en échec attendu (Invalid pending public fougue operation), branche identique à f1d4bb2, zéro fichier modifié, aucune sauvegarde supplémentaire. Recette distante fougue consolidée validée. Prochaine étape : audit des gardes et référentiels officiels, comparaison sémantique rev40, validation finale. Aucune bascule.

Audit des gardes : session.py 450ccb6 interdit les identifiants learning- dans la fougue ordinaire, les décisions spend/decision contradictoires et l'application générique d'une opération avec relance -fougue en attente. Compatibilité des anciens identifiants ordinaires conservée. Tests de régression ee5d30f, relectures conformes ; CI non encore disponible. Vérifier CI puis synchroniser la branche isolée et contrôler les gardes avant audit A1-A7 et référentiels. Aucune bascule.

CI des gardes 51491454568 réussie sur ee5d30f. Session synchronisée sur test-recette-finale (274ee47), SHA du blob identique à main testé, diff limité à engine/session.py. Prochaine étape : recette négative distante des gardes puis audit A1-A7 et référentiels. Aucune bascule.

Recette négative distante : décision fougue contradictoire (spend=true, decision=false) déclenchée c9e25ee75357482677f0bf61a3b0fc669adc73c6, requête relue conforme. Vérifier erreur Conflicting fougue decisions et branche inchangée avant poursuite des gardes. Aucune bascule.

CI 51491732373 : rejet attendu Conflicting fougue decisions confirmé, branche identique à c9e25ee, aucun fichier modifié. Deuxième recette négative (identifiant learning- via fougue ordinaire) déclenchée ade81d9a7e2bdd12bc2a20d77233eb9b7834f34e et requête relue conforme. Vérifier Invalid fougue operation identity et absence de sauvegarde. Aucune bascule.

CI 51491843301 : rejet Invalid fougue operation identity confirmé, branche identique à ade81d9, zéro fichier modifié. Deux gardes fougue validées à distance ; garde application initiative avec relance en attente couverte par test unitaire ee5d30f, recette distante spécifique encore à faire. Relecture de 04 A1–A7 : conserver A1–A4 et contrôle narratif A6 sous responsabilité MJ, A5 routage documentaire et A7 transitions attestées ; audit du routage effectif A6 avant tirage important et référentiels officiels restant à terminer. Aucun changement de règles ni bascule.

### Limite de finalisation (instruction joueur)
GPT reste le MJ : interprétation des règles, choix des jets nécessaires, contexte A6, PNJ, narration et conséquences. Python reste un outil de calcul et de persistance. Ne pas ajouter de moteur décisionnel ni multiplier les recettes redondantes : la garde initiative est déjà couverte par la CI unitaire 51491454568 et le parcours complet initiative par la recette distante validée. Conserver les PDF comme références officielles ; structurer uniquement les données mécaniques utiles, à la demande, sans transcription exhaustive préalable. Priorité restante : vérifier intégrité rev40, rendre le runtime utilisable sur main sans importer les données de recette, vérifier le protocole de reprise puis demander validation explicite. Aucune bascule à ce stade.

Complément joueur : avant validation, préparer les référentiels mécaniques utiles (bestiaire, êtres, sorts, potions, ingrédients, objets, blessures et modificateurs), en JSON sourcé et aide Markdown pour les règles. Bibliothèque : livre v1.12 et PDF thématiques retrouvés dans le dossier Harry Potter JdR - Lucius Ashcroft. Les PDF thématiques générés doivent être recoupés avec les sources officielles ; aucune donnée supposée. Pas de moteur décisionnel supplémentaire. Extraction et contrôle des données restent à effectuer.

Bestiaire : premier lot partiel dans campaign/bestiary_reference.json (5 profils arachnides, Geek-It v1.2, pages imprimées 17–19). Données mécaniques extraites, références de pages conservées ; contrôle visuel des tableaux et couverture restante à terminer. Aucun raccord moteur ni changement de campagne. Commit d1be2d2570506eca4bad292a4789cf725f911c68.

CI premier lot 51492838423 réussie. Bestiaire étendu à 11 profils (pages imprimées 17–23), commit d6beab6357377e0e9075035fc8c10f1b478bfacc, relecture conforme. Extraction textuelle contrôlée, vérification visuelle encore requise avant activation. Prochain lot page imprimée 24. Aucune bascule.

Bestiaire : CI deuxième lot 51493006471 réussie. Troisième lot (7 profils, pages imprimées 24–27) ajouté, commit 5715b4e, relecture conforme, total 18 profils. Contrôle visuel encore requis, CI troisième lot à confirmer. Prochain lot page imprimée 28. Aucune bascule.

CI troisième lot 51493265713 réussie. Quatrième lot : Centaure, Abraxan, Ethonan, Gronian (pages imprimées 28–30), total 22 profils, commit 533e4742b4c246df10def8b96ada79548fd78098, relecture JSON conforme. Classification variable XX–XXXX conservée et PV de référence repris tels que publiés. Contrôle visuel et CI à confirmer. Reprendre Sombral page imprimée 30–31. Aucune bascule.

CI quatrième lot 51493414130 réussie. Cinquième lot : Sombral, Chaporouge, Chimère (pages imprimées 30–32), total 25 profils, commit df3e34ad4c0f32396f586f6dcb0837ad8c0ed629, relecture JSON conforme. Contrôle visuel et recoupement officiel encore requis ; CI à confirmer. Reprendre page imprimée 33. Aucune bascule.

CI cinquième lot 51493687924 réussie. Sixième lot : Ciseburine, Clabbert, Crabe de feu, Croup (pages imprimées 33–35), total 29 profils, commit bcaaae50292cc332a2097e7a7ffa5f20f04aef6c, relecture JSON conforme. Chance du jet de flamme non indiquée : null, sans invention. Contrôle visuel et recoupement officiel encore requis ; CI à confirmer. Reprendre page imprimée 36. Aucune bascule.

CI sixième lot 51493887548 réussie. Septième lot : Curupira, Demiguise, Démonzémerveille, Diablotin (pages imprimées 36–38), total 33 profils, commit 1ba93440453939973d7a48cac4372fbb27b3ade8, relecture JSON conforme. Bonus animal Curupira séparé du seuil de base pour éviter le double comptage. Contrôle visuel et recoupement officiel encore requis ; CI à confirmer. Reprendre page imprimée 39. Aucune bascule.

CI septième lot 51494050580 réussie. Huitième lot : 37 profils, pages 39–40 ajoutées, commit 7c5c53ba384039d8da461aab4048624aba69b693. Dragons pages 41–50 à intégrer séparément, formules publiées prioritaires sur moyennes incohérentes, contrôle visuel requis. Aucune bascule.

CI huitième lot 51494431711 réussie. Neuvième lot : trois dragons, pages imprimées 41–44, total 40 profils, commit 9e4389aabaab4d2b772e5224ac366165011c5d9a, relecture JSON et contrôle visuel de ce lot conformes. Divergence souffle Dent-de-vipère (5d6 tableau, 6d6 description) signalée pour arbitrage MJ. Reprendre Magyar à pointes page 44. CI à confirmer. Aucune bascule.

CI neuvième lot 51494682095 réussie (contrôle précédent). Dixième lot : Magyar à pointes et Noir des Hébrides, pages imprimées 44–45, total 42 profils, commit ec42393299809d0f66b2e23cde1b8dff11872a71, relecture conforme. Divergences souffle tableau/description conservées. Reprendre page 46. CI à confirmer. Aucune bascule.

CI dixième lot 51538244647 réussie. Onzième lot : Norvégien à crête et Opalœil des Antipodes, pages imprimées 46–47, total 44 profils, commit b1378d0e6df5fe7ee87a83526917dff251b9729e, contrôle visuel et relecture conformes. Formule FOR du Norvégien conservée malgré moyenne imprimée incohérente. Reprendre page 48. CI à confirmer. Aucune bascule.

CI lot 11 51538448293 réussie. Lot 12 : Pansedefer ukrainien, Suédois à museau court, Vert gallois (pages 48–50), total 47 profils, commit c8c50178ab233b65fb61e5ef258408b16a929c10, contrôle visuel et relecture conformes. Dragons terminés. Divergences tableau/description conservées. Instruction joueur : regrouper tous les arbitrages à la fin, sans interrompre l'extraction. Reprendre page 51 (hybrides et œufs). CI à confirmer. Aucune bascule.

CI lot 12 51538686351 réussie. Lot 13 : 18 profils ajoutés (pages imprimées 52–61), total 65, commit 6b8c333bb73337eda4fbbc6bdad4a7bf6c706052, relecture JSON conforme. Familiers ordinaires sans classification publiée : null. Nixe et Ombrea à caractéristiques fixes. Contrôle visuel restant, CI à confirmer. Page 51 hybrides/œufs sans profil chiffré : référence PDF; capacités additionnelles des familiers p.57 à structurer séparément (coûts), Vlad p.61–62 à compléter. Reprendre p.62. Arbitrages différés. Aucune bascule.

CI lot 13 51538998557 réussie. Lot 14 : 11 profils dont Vlad et variantes de goules, pages imprimées 62–66, total 76, commit d46e4d00b647a3b7239b8880b5c13296f9696e23, contrôle visuel et relecture JSON conformes pour ces pages. Goule caméléon hérite du profil classique; PV imprimés conservés. CI à confirmer. Reprendre page 67. Aucune bascule.

CI lot 14 51539617486 réussie. Lot 15 : six profils (Grapcorne, Griffon, Grinchebourdon, Hippocampe, Hippocampe monture, Hippogriffe), pages imprimées 67–70, total 82, commit d14a909e50ee7f013b064ffeebadb2cff1c5486b, contrôle visuel et relecture JSON conformes. Divergence de dégâts du coup de tête Hippocampe consignée pour arbitrage final. Reprendre Horglup pages 70–71. CI à confirmer. Aucune bascule.

CI lot 15 51540177707 réussie. Lot 16 : huit profils pages imprimées 70–75, total 90, commit a8f1395449fd719091d1a34917879130cf152226, contrôle visuel et relecture JSON conformes. Kappa sans eau : armure non répétée, INT 2–3 sans formule ; Jackalope moyenne TAI incohérente ; Leucrotta cumul vigilance à arbitrer. Reprendre p.76. CI à confirmer.

Contrôle demandé du livre de base v1.12 : arborescence main vérifiée, règles rapides Markdown et modules mécaniques Python présents, mais pas de référentiel complet du livre ni de catalogues structurés sorts/potions/ingrédients/objets. Après bestiaire, établir couverture chapitre par chapitre du PDF officiel, compléter les données et aides manquantes en JSON/Markdown sourcés sans dupliquer les calculs Python existants. Vérifier dons, désavantages, compétences, blessures, maladies et modificateurs. Aucune bascule avant validation explicite.

CI lot 16 51540473196 réussie. Lot 17 : sept profils pages imprimées 76–79, total 97, commit 005563387785ff746a45f9ca65ae012821aae39a, relecture JSON conforme. Contrôle visuel restant. Classification louveteau non publiée : null ; moyenne FOR limace incohérente, formule conservée. Reprendre p.80. CI à confirmer. Aucune bascule.

CI lot 17 51540697652 réussie. Lot 18 : cinq profils pages imprimées 80–83, total 102, commit 58782fb008a11601563aa9317ccf58187c871c86, relecture JSON conforme. Dard Manticore seuil non publié : null ; intervalles de résistance Matagot et Murlap à arbitrer. Contrôle visuel restant. Reprendre p.84. CI à confirmer. Aucune bascule.

CI lot 18 51540896504 réussie. Lot 19 : dix profils pages imprimées 84–89, total 112, commit 9a4e73713bc2aa9c7f9ad36211c1e7b1cbe8737b, relecture JSON conforme. Trois tailles Occamy distinctes; moyennes incohérentes et dégâts non chiffrés conservés. Contrôle visuel restant. Reprendre p.90. CI à confirmer. Aucune bascule.

CI lot 19 51541125128 réussie. Lot 20 : dix profils pages imprimées 90–96, total 122, commit 2ec50eb14eae77d0285200171e9d36a70a9febd3, relecture JSON conforme. Classification propre salamandre géante non publiée : null ; moyennes Qilin divergentes conservées en note. Contrôle visuel restant. Reprendre Scroutt à pétard p.96–97. CI à confirmer. Aucune bascule.

CI lot 20 51541373379 réussie. Lot 21 : dix profils pages imprimées 96–103, total 132, commit 196f3e147b3d3e7ecac230e2f1fbae159cb82b0c, relecture JSON conforme. Intervalles de résistance Scroutt et Snallygaster divergents, PV Serpent de mer conservés tels qu'imprimés. Contrôle visuel restant. Reprendre Troll des montagnes p.103–104. CI à confirmer. Aucune bascule.

CI lot 21 51541617777 réussie. Lot 22 : treize derniers profils pages imprimées 103–113, total 145, commit 97bdb991445006080713679f528847e6f5397131, relecture JSON conforme. Formules et PV imprimés conservés, divergences signalées. Contrôle visuel restant. Prochaine étape : consolider bestiaire (couverture, options familiers p.57, classification p.114, contrôle visuel restant et arbitrages), puis référentiels du livre de base v1.12. CI à confirmer. Aucune bascule.

CI lot 22 51541917918 réussie. Consolidation : 145 noms uniques, couverture des pages 17–113 sauf p.51 (hybrides et œufs sans profil complet). Dix options familiers p.57 et index dangerosité p.114 intégrés dans campaign/bestiary_supplements_reference.json, commit 9fa476dbc4e3bb3e111ca8c7d6e532cb8da46cde, contrôle visuel des deux pages et relecture Git conformes. Index indépendant, doublons et graphies conservés. CI à confirmer. Restent contrôle visuel des profils non vérifiés, consolidation des divergences (27 notes abilities.source_note recensées, non exhaustives), arbitrages différés puis référentiels v1.12. Aucune bascule.

CI compléments 51542168689 réussie. Instruction joueur : arbitrages en fin de migration via un module interactif dans ChatGPT, sans application externe ni moteur décisionnel. Présenter les divergences sourcées, les options et la recommandation MJ, recueillir les choix explicites puis enregistrer les décisions validées dans GitHub. Registre initial campaign/bestiary_arbitration_pending.json : 27 cas issus des notes existantes, décisions nulles, commit f29c56147ef4e07b37345af5e3ec678ca6072ad5, relecture conforme. Registre non exhaustif à compléter lors des contrôles visuels et des autres extractions. Aucun arbitrage automatique. CI à confirmer. Prochaine étape : contrôle visuel restant du bestiaire puis couverture du livre v1.12. Aucune bascule.

CI registre 51542400627 réussie. Contrôle visuel p.67–69 : Grapcorne, Griffon, Grinchebourdon, Hippocampe et monture : caractéristiques, attaques, PV, armure et compétences conformes. Distinction attaque ordinaire et charge conservée ; divergence de la remarque monture déjà recensée. Grapcorne : comportement temporairement docile devant adversaire supérieur à interpréter par MJ ; Griffon : poudre d'ongle ingrédient à reprendre dans catalogue. Reprendre contrôle p.70. Aucun arbitrage ni changement de campagne.

Contrôle visuel p.70–75 : neuf profils (Hippogriffe à Leucrotta, variante Kappa incluse), tableaux conformes. Divergences déjà recensées maintenues. Précisions à retenir : Horglup venin de Musard détruit adultes et spores (pas antidote aux symptômes établi) ; Kappa concombre nominatif dans description, tout concombre dans capacité Obsession ; Kelpi profil chevalin, attirance dissipable par contre-sort ou potion. Ingrédients à reprendre : corne Hodag, ramure Jackalope, plumes Jobarbille. Reprendre p.76. Aucun arbitrage ni changement de campagne.

Contrôle visuel p.76–79 : sept profils, tableaux conformes. Limace de feu : divergence moyenne FOR déjà recensée ; louveteau sans classification propre. Licorne : classification 4 liée au respect, non à l'agressivité ; ingrédients crin, corne, sang (vente interdite) à reprendre. Pistage des loups-garous conditionné au repérage préalable par PER. Malagrif : effet de malchance confirmé, ingestion distincte (fièvre et urticaire, sans valeurs chiffrées). Reprendre p.80. Aucun arbitrage ni changement de campagne. CI du précédent commit documentaire : aucun run push retourné.

Contrôle visuel p.80–89 : quinze profils, tableaux conformes aux valeurs transcrites. Divergences déjà recensées maintenues ; Manticore intervalle 010–000 pour 90% annoncé, Murlap 78–000 pour 25%, Matagot 020–000 pour 80% : à vérifier dans le registre final. Phénix : chant bénéfique temporaire, fougue temporaire disparaissant après une heure si inutilisée. Ingrédients à reprendre : peau de Moke, tentacules de Murlap, venin de Musard, piquants de Noueux, coquilles Occamy, plumes Oiseau-tonnerre et Phénix, larmes Phénix. Reprendre p.90. Aucun arbitrage ni changement de campagne. CI du précédent commit documentaire : aucun run push retourné.

Contrôle visuel p.90–96 : dix profils complets, de Povrebine à Sasabonsam, tableaux conformes. Scroutt entamé, à contrôler avec p.97. Précisions : Qilin sortilège de mort retire un tiers des PV maximum (non des PV courants) ; Quintaped trois attaques au minimum, quatre selon position ; Rougarou pistage après repérage PER ; Runespoor obéissance au Fourchelangue. Ingrédients à reprendre : sang Qilin (magie noire), sang Re’em (hors marché), poil Rougarou (baguette), œufs Runespoor, sang Salamandre. Divergences existantes maintenues. Reprendre p.96–97. Aucun arbitrage ni changement de campagne. Aucun run push retourné pour le précédent commit documentaire.

Contrôle visuel p.96–101 : sept profils complets (Scroutt à pétard à Snallygaster), tableaux conformes au JSON. Sphinx entamé, à terminer p.102. Divergences à arbitrer : Scroutt PER 2d6+3 moyenne imprimée 9, DEX 2d6+2 moyenne 8 ; résistance 80% intervalle 020–000 ; Serpent de mer PV imprimés 18 malgré CON et TAI ; Snallygaster résistance 15% annoncée mais intervalle 091–000. Ingrédients : œufs gelés Serpencendre (amour, Felix Felicis, fièvre), cornes et joyau Serpent cornu, cordes vocales Snallygaster (baguettes). Aucun arbitrage ni changement de campagne. Reprendre p.101–102. Aucun run push retourné pour le précédent commit documentaire.

Contrôle visuel p.101–105 : Sphinx, Strangulot, Tébo, Troll des montagnes et Troll des forêts conformes aux tableaux et capacités. Troll des rivières : tableau conforme, capacités à terminer p.106. Sphinx : résistance 10%, intervalle 091–000 cohérent ; énigme déterminée par réussite, réaction interprétée par MJ. Tébo : peau utilisable pour vêtements (réduction 1–3) ; moustache de Troll pour baguettes. CI des trois derniers commits de données : 51542400627, 51542168689, 51541917918 réussies. Reprendre p.106 jusqu'à 113. Aucun arbitrage ni changement de campagne.

Contrôle visuel p.106–113 terminé : onze profils (Troll des rivières à Zouwu), tableaux conformes. Compléments capacités Troll des rivières, Vouivre et Womatou ; précision divergence Zouwu. 145 profils, commit eb1f3292b7fc04f5177f28ee2a5e40720f189cf6, JSON relu. Ingrédients à reprendre : déjections Veaudelune, sécrétions Ver luisant et Veracrasse, venin Verlieu, poil Womatou. CI du commit de données à confirmer. Prochaine étape : consolider divergences et options familiers p.57, puis référentiels suivants. Aucun arbitrage ni changement de campagne.

CI bestiaire 51544578016 réussie. Options familiers p.57 déjà présentes dans bestiary_supplements_reference.json : dix options contrôlées visuellement, conformes. Registre bestiary_arbitration_pending.json consolidé à 31 cas documentés, commit 80dcb1e1031a87116ac7d22a71fc1719a1d07bb9, relecture conforme ; arbitrages différés, registre non exhaustif. Prochaine étape : couverture chapitre par chapitre du livre officiel v1.12 et référentiels mécaniques manquants. Aucun changement de campagne ni bascule.

## Plan accéléré proposé — à valider par le joueur
CI registre 51544834476 réussie. Objectif indicatif : dix lots, sous réserve de blocage. 1 audit couverture v1.12/moteur ; 2 sorts ; 3 potions/ingrédients/objets ; 4 dons/désavantages/prodiges/compétences ; 5 blessures/maladies/poisons/malédictions/modificateurs ; 6 êtres/esprits/non-êtres ; 7 arbitrages interactifs regroupés ; 8 intégrité rev40 ; 9 runtime main et contrôle final ; 10 validation explicite et reprise. Structurer les données nécessaires aux calculs, indexer les références secondaires et les consulter à la première utilisation. Réutiliser les tests validés, ne pas ajouter de moteur décisionnel. Ce plan proposé ne modifie pas les règles ni la fiction et ne vaut pas autorisation de bascule. Prochaine action après accord : lot 1.

Plan accéléré accepté par Go. Lot 1 : audit de routage des 36 chapitres du manuel v1.12 (sommaire p1–8), arborescence, règles rapides et CLI. Matrice campaign/rules_coverage_v112.md, commit 70f37fe9e2736353148f3177f5699973b6e593e1, relue. Pas de nouveau moteur requis par cet audit ; conformité détaillée des règles spécifiques à vérifier aux lots 2–6 ou avant usage. Prochain lot 2 : sorts. Aucune bascule ni modification de campagne.

Lot 2 entamé : campaign/spells_reference.json, 27 sorts p.116–117, contrôlés sur PDF (pagination +7), commit 52f983c52acc1b89b0bd3084477f39517ee419e1. FC/FE conservés comme malus imprimés, notation Capilum à arbitrer. Reprendre p.118 (PDF 125). CI à confirmer. Aucune bascule.

CI sorts 51545868697 réussie. Lot 2 : 54 sorts supplémentaires p.118–120, total 81, commit 8ca6913cc74edcfa85664b7b484985d2dd17e3d9, JSON relu. Niveaux 0 et 1 couverts, niveau 2 entamé. Reprendre p.121 (PDF 128). CI à confirmer. Aucune bascule ni modification de campagne.

CI sorts 51546117668 réussie. Lot 2 : 31 sorts supplémentaires p.121–122, total 112, commit b99d9680c804c35c4c575d89a9524fc7b4ed6e2c, JSON relu. Divergences à arbitrer : Colle extrême FOR×4 au lieu de ×3 (plus facile), Brouillard FE 10/20 imprimé et cible non renseignée, Cuisant décrit comme maléfice sans sous-type explicite. Reprendre p.123 (PDF 130). CI à confirmer. Aucune bascule ni modification de campagne.

CI sorts 51546333072 réussie. Lot 2 : 31 sorts supplémentaires p.123–124, total 143, commit e7faef58990bd27632151a73f47eb392aeaa8e2c, JSON relu sans doublon. Libération décrite comme maléfice sans sous-type explicite ; durée Gicle-pus 1d4-1 h conservée ; Entrave action 3 rounds et extrême 4 rounds conservés. Reprendre p.125 (PDF 132). CI à confirmer. Aucune bascule ni modification de campagne.

## Point de reprise — 24 décembre 2026
CI du lot sorts p.123–124 : 51546564402 réussie (e7faef5). Catalogue relu : 143 entrées, 143 noms uniques. Bestiaire : 145 profils contrôlés, 31 divergences recensées à arbitrer en fin de migration. Lot 1 terminé ; lot 2 en cours. Reprendre directement p.125 imprimée (PDF 132) du manuel Harry-Potter-JdR-v1.12.pdf, Bibliothèque ChatGPT, dossier Harry Potter JdR - Lucius Ashcroft (file_00000000818881f4a7fb7287c3a2b1b6). Continuer par lots aussi larges que raisonnablement vérifiables, puis lots 3–10 du plan accéléré accepté ci-dessus. Conserver les divergences sourcées sans arbitrage automatique ; module interactif ChatGPT en fin de migration, décisions explicites enregistrées dans GitHub. Vérifier chaque commit, CI et relecture ; actualiser le README. GPT reste MJ, Python calcule et sauvegarde. Aucun changement de fiction, aucune bascule avant validation explicite ; révision 40 autoritative. Ne pas importer les données de recette sur main.

Lot 2 : 15 sorts p.125 (PDF 132), total 158 noms uniques, commit 5d6365f0cc86473bda32d3e07a6ef8319c43e467, relecture JSON conforme. CI : [{"id":51547291138,"status":"queued","conclusion":null}]. Reprendre p.126 (PDF 133). Aucun arbitrage ni changement de campagne.

CI p.125 51547291138 réussie. Lot 2 : 31 sorts p.126–127 (PDF 133–134), total 189 noms uniques, commit 17d636d3f54bc898b1277617928581330404724d, relecture JSON conforme. Niveau 2 terminé, niveau 3 entamé. Videntraille notation POU×CON conservée, à arbitrer. CI [{"id":51547467638,"status":"queued","conclusion":null}]. Reprendre p.128 (PDF 135). Aucun arbitrage ni changement de campagne.

CI p.126–127 51547467638 réussie. Lot 2 : 29 sorts p.128–129 (PDF 135–136), total 218 noms uniques, commit 2c6b374e4a850c21f71b12e77cb2ac12077ad67c, JSON relu. Arbitrages différés : Explosion de caisse cible absente et incantation identique à Ouvre-Caisse ; Herbivicus cible P imprimée malgré effet végétal ; Lapifors cible O mais animaux mentionnés ; Ebublio maléfice décrit sans sous-type explicite. CI []. Reprendre p.130 (PDF 137). Aucun changement de campagne.

CI p.128–129 51547600756 réussie. Lot 2 : 37 entrées p.130–131 (PDF 137–138), total 255 entrées, 254 noms distincts, commit 61d95c474ba4178edf798a0821320e50431a8d68, JSON relu. Niveau 3 terminé, niveau 4 entamé. Arbitrages différés : homonymes Répulsion (Repulso niveau 2 / Depulso niveau 3), Oscausi et Bouche soudée (même incantation, effets/durées différents), Rocket et Sortilège de roquette, notation POU×DEX du tireur de flèche, CHA-2 Urticaire, durée 1d4-1 jours Saucisson, FE absente Alarme malgré formule extrême. Ne pas dédupliquer automatiquement. CI [{"id":51547734684,"status":"queued","conclusion":null}]. Reprendre p.132 (PDF 139). Campagne inchangée.

CI p.130–131 51547734684 réussie. Lot 2 : 29 entrées p.132–133 (PDF 139–140), total 284 entrées, 282 noms distincts, commit 317d2ddd1e1eba6af9a82948587d4aa679ce781e, JSON relu. Arbitrages différés : homonyme Lévitation de corps, notation POU×POU Confusion, cible absente Invocation au serpent. CI []. Reprendre p.134 (PDF 141). Campagne inchangée.

CI p.132–133 51547868215 réussie. Lot 2 : 30 entrées p.134–135 (PDF 141–142), total 314 entrées, 312 noms distincts, commit e507e8d76d2fe23e65e658f13a0324cdc9fde841, JSON relu. Niveau 4 terminé, niveau 5 entamé. Arbitrages différés : Titillando dégâts extrêmes létaux malgré dégâts ordinaires non létaux, Mimétisme formule extrême sans FE, Séduction formulation du délai de relance ambiguë. CI [{"id":51548021864,"status":"queued","conclusion":null}]. Reprendre p.136 (PDF 143). Campagne inchangée.

CI p.134–135 51548021864 réussie. Lot 2 : 33 entrées p.136–137 (PDF 143–144), total 347 entrées, 345 noms distincts, commit 635f1b1525c5682bf05b1af92eaf4b1931b025c2, JSON relu. Niveau 5 terminé, 5+ entamé (niveau représenté par chaîne "5+"). Arbitrages différés : Plumeau en furet cible A imprimée, Vinaigre en Vin type E mais maîtrise métamorphose, Legilimens notation opposition POU/(POU×1). CI []. Reprendre p.138 (PDF 145). Campagne inchangée.

CI p.136–137 51548175896 réussie. Lot 2 : catalogue complet p.116–139, 366 entrées, 363 noms distincts, 19 dernières entrées p.138–139 (PDF 145–146), commit e4ab6ac24d2ed8b05823201d5b56267d6992f1dd, JSON relu. Extension niveau 5+ conservée distincte du niveau 5 ; FC variable représentée par null pour Guérisons magiques et Recherches magiques, type Varie conservé. Arbitrages différés. CI [{"id":51548311825,"status":"queued","conclusion":null}]. Prochaine étape : lot 3 potions, ingrédients et objets selon plan accéléré ; vérifier aussi raccord du catalogue et règles FC/FE (p.139 et suivantes) avant validation finale. Campagne inchangée.

Complément lot 2 : pages 140–149 (PDF 147–156) consultées ; raccord mécanique restant à vérifier : apprentissage, baguettes, informulés, formules extrêmes (dont réduction de moitié du temps total sur jet réussi si FE subie pendant apprentissage, règle annexe), création libre de sorts (chap. 13, p.146–149). Ne pas limiter les créations au catalogue. CI catalogue 51548311825 réussie. Reprendre p.150 (PDF 157), puis lot 3 selon plan. Aucun changement de campagne.

Lot 3 entamé : p.150–154 (PDF 157–161), six potions de fabrication et trois méthodes d'intelligence indexées dans campaign/magical_crafting_reference.json, commit 869e97a7f8922bb7c81d265a0e96fb7b4d7e94aa, relecture exacte. Trois divergences différées (INT conscience, support coffret, permanence sans combinaison). Référentiel partiel, consulter chapitre 14 pour étapes et exemples ; aucun moteur de création fermé. CI [{"id":51548610378,"status":"queued","conclusion":null}]. Reprendre p.155 (PDF 162). Aucun changement de campagne.

CI fabrication 51548610378 réussie. Lecture p.155–159 (PDF 162–166), index anticipé du lot 4 : campaign/mental_animagus_reference.json, commit d297c550fce9d5d35e4056291b917cd5107c48b5, relecture exacte. Questionnaire Animagus : symboles non vérifiés dans extraction texte, ne pas recalculer la forme existante ; rituel à consulter p.157. CI [{"id":51548755202,"status":"queued","conclusion":null}]. Reprendre p.160 (PDF 167), poursuivre lot 3 et indexer les chapitres intermédiaires selon leur thème. Aucun changement de campagne.

CI dons mentaux 51548755202 réussie. P.160–164 (PDF 167–171) lues : index partiel hybrides, six ascendances et trois générations, campaign/hybrid_reference.json, commit 6c771b37c5ca135613b5dbbe40c3350cb7956c06, relecture exacte. Capacités qualitatives et résurgences à compléter ; p.164 conseils MJ, pas de mécanique à imposer. Précision joueur : Animagus est un don déjà possédé par Lucius ; vérifier concordance rev40 lors du contrôle final, ne pas imposer rituel rétroactif ni réinitialiser forme ou maîtrise. CI []. Reprendre p.165 (PDF 172). Campagne inchangée.

CI hybrides 51549002820 réussie. P.165–170 (PDF 172–177) consultées : conseils de scénario et enseignants, jeu solo, premier acte magique, admission et répartition. Pas de nouvelle mécanique nécessaire pour la campagne active ; recommandation facultative de trois PJ non retenue (Lucius seul PJ selon protocole existant). Ne pas imposer de trame narrative ni refaire admission/répartition. Questionnaire de répartition à partir de p.171 à consulter. Reprendre p.171 (PDF 178). Campagne inchangée.

P.171–178 (PDF 178–185) consultées : questionnaire Choixpeau 30 questions, compatibilité points/30×100, choix possible si scores proches ; symboles des maisons non vérifiés dans extraction, ne pas refaire répartition. Création PNJ p.176–177 : 3d6 pour chacune des 8 caractéristiques, 4,5 points avantages, 350 compétences, affinité baguette +10%, un sort niveau 0 et un niveau 1 ; rivaux facultativement créés comme PJ. P.178 : malus FOR/CON/TAI par âge 11–15 ans -5/-4/-3/-2/-1 puis 0 ; recalcul dérivés ; bonus cumulés compétences années 2–7 respectivement 40–50, 90–110, 150–180, 210–250, 280–330, 350–410. Vérifier raccord moteur de création/progression avant validation, sans recalcul rétroactif. CI du commit documentaire d5d3935 non retournée par API. Reprendre p.179 (PDF 186). Campagne inchangée.

P.179–186 (PDF 186–193) : campaign/school_rules_reference.json créé et relu exactement, commit 2dce2ab9128cf5af2f501ec7ea145ed9f39be649. Tables devoirs, examens, plafonds, création avancée. Divergences à arbitrer : âges p.180 et diminutions de nombres de sorts entre années ; valeurs imprimées conservées, aucune attribution automatique. Raccord moteur scolaire à vérifier, pas de recalcul historique. Points de maison p.186 : préfets ne sanctionnent pas les autres préfets. CI [] ; CI dd8317d non retournée. Reprendre p.187 (PDF 194). Campagne inchangée.

CI référentiel scolaire 51549547797 réussie. P.187–194 (PDF 194–201) : school_rules_reference.json enrichi, commit 019da7974fb1f303edafe081aa3adca79dd2f9a4, relecture exacte. 19 retraits distincts, 16 gains, 20 punitions, calendrier et expérience vacances/fin d'année, gestion temporelle flexible. Arbitrages différés : plage imprimée 081-000, montant humeur automatique, figures de balai proches, dés de progression p.179/p.190, calendrier imprimé vs actif. Tables d'humeur facultatives, aucun changement rétroactif. Raccord moteur restant. CI [{"id":51549723661,"status":"queued","conclusion":null}]. Reprendre p.195 (PDF 202). Campagne inchangée.

CI scolaire 51549723661 réussie. P.195–202 (PDF 202–209) : duel_rules_reference.json (67 lignes de sorts, modalités et initiative) et quidditch_rules_reference.json (partiel, bases) créés et relus exactement. Arbitrages différés : informulés selon modalités, Lévitation de corps deux niveaux, type b dégâts indirects, club officiel dès 3e année sans rétroactivité. Raccord moteur restant. Commits et CI [{"sha":"4a75b7d5a4d2e08d91dd3197b506e5dcf8cde929","runs":[{"id":51549856156,"status":"in_progress","conclusion":null}]},{"sha":"37f80dbdcdf54e794860cd43d11fe0e7ed83643d","runs":[{"id":51549873569,"status":"in_progress","conclusion":null}]},{"sha":"0fbc0c27d229d254de5678f78e8eab802bf67255","runs":[]}]. Reprendre p.203 (PDF 210). Campagne inchangée.

CI duels et Quidditch précédentes 51549856156, 51549873569, 51549903176 réussies. P.203–209 (PDF 210–216) : référentiel Quidditch complété et relu, commit 5bcc4cc94c059e7b6b85417f6f48512506655583 ; divergences PERx3/x5, minimum dégâts non létaux et signe exemple. Bavboules p208 : règles narratives, 14 boules par joueur et une de lancer, variantes bouchon et trou. Clubs p209 entamés. Pratique duel p196 précisée dans référentiel, commit 04b2bce50ee9c86fea389f68fcffec915a2abf8c ; fréquence non chiffrée, +1/an max +5 cumulable +2 création, vérifier historique Lucius sans attribution rétroactive. CI nouvelles à contrôler. Reprendre p.210 (PDF 217). Campagne inchangée.

P.210–217 (PDF 217–224) : clubs_currency_reference.json, 12 clubs, création libre et monnaie, commit 106d1f0c5957aaa0e2a7c9d63bdab2ce175959d4, relecture exacte. Arbitrages minimum XP 1d4-2, taux/salaires et anciennes monnaies. Vérifier historique de pratique duel Lucius (joueur signale entraînements personnels avec Phaedra et duels violents remarquables), durée et régularité, sans modifier rev40. CI nouvelle à contrôler. Reprendre p.218 (PDF 225). Campagne inchangée.

P.218–225 (PDF 225–232) consultées : prices_reference.json, 79 montants imprimés partiels, commit faafa4caa8f946328e06853712982597aa869f7d, devises non extraites (contrôle visuel obligatoire avant usage), autres catégories à compléter. Écoles étrangères : règles de base communes, adaptations facultatives sans effet sur Poudlard ; Beauxbâtons et début Castelobruxo consultés. Reprendre p.226 (PDF 233). Arbitrage demandé par joueur : initiative de duel, difficulté croissante pour chaque +1, aucun +5 automatique après cinq ans de simples entraînements ; distinguer règle imprimée p196 et proposition maison, appliquer également PJ/PNJ, valider en fin de migration. Aucun changement rev40. CI prix à contrôler.

P.226–243 (PDF 233–250) parcourues : fin du manuel v1.12. Écoles étrangères : adaptations facultatives, aucune application automatique à Poudlard ; Ilvermorny axiomes +1, Mahoutokoro et Uagadou malus sans baguette supplémentaire 20%, Uagadou Animagus gratuit facultatif et partage progression auto-métamorphose ; lacune âge 8 ans Mahoutokoro à ne pas extrapoler. Fiches, index et historique des versions consultés. CI prix 51550561066 réussie. Lecture intégrale terminée, extraction structurée et raccord moteur non terminés. Prochaine étape : audit des référentiels et du moteur selon plan accéléré, prioriser potions/ingrédients/objets p94–114, dons/compétences et blessures, vérifier devises visuellement, consolider divergences avant arbitrages interactifs. Ne pas modifier rev40 ni reprendre le jeu.

Audit lot 3 : couverture confirme potions p81–95 et ingrédients p96–114. Index partiel campaign/potions_reference.json créé p83–85, 43 entrées distinctes, relecture exacte, commit ad03eb795e520e5d1e65ddead81942b8d74c75b1. Effets et recettes non intégrés, contrôle visuel restant, pas d'usage moteur. Reprendre p86 (PDF93), compléter catalogue puis effets et ingrédients. CI README précédent non retournée. Aucun changement campagne.

Lot 3 : potions p86–92 (PDF93–99), 85 entrées ajoutées, total 128 noms distincts, commit e5a4c193aa70090f415ea9b026f152fc5410fbcf, relecture exacte. Exceptions Babillage -30 et Combinaison -60 conservées. Divergences de rareté avec chapitre fabrication à arbitrer. CI [{"id":51551098228,"status":"queued","conclusion":null}]. Reprendre p93 (PDF100), puis ingrédients. Effets, recettes, contrôle visuel et raccord moteur restent à faire. Campagne inchangée.

Lot 3 p93–95 (PDF100–102) : index nominal terminé, 139 entrées distinctes dont recherches en potions, règles de fabrication, doses, critiques et apprentissage intégrées. Commit 8b11cd16d9bd1d5dbc06b3b46a9e176cf790a1a1, relecture exacte. CI précédente 51551098228 réussie ; nouvelle CI [{"id":51551953903,"status":"queued","conclusion":null}]. Effets et recettes incomplets, contrôle visuel et raccord moteur requis. Reprendre ingrédients p96 (PDF103). Aucun changement campagne.

Lot 3 ingrédients p96–99 (PDF103–106) : campaign/ingredients_reference.json créé, 43 noms distincts et raretés, cinq facteurs de création libre et règle de rareté maximale. Commit f548fe3c2ab32217c8c9c4fca562505ff0e41a7d, relecture exacte. CI potions 51551953903 réussie ; CI ingrédients [{"id":51552155815,"status":"queued","conclusion":null}]. Associations, propriétés, prix et contrôle visuel restant à intégrer. Reprendre p100 (PDF107). Campagne inchangée.

Lot 3 ingrédients p100–103 (PDF107–110) : 73 noms et raretés ajoutés, total 116 distincts, commit b18e5ada262717683adc4fd3f3ca6bb933b3a4e9, relecture exacte. CI précédente 51552155815 réussie ; nouvelle CI []. Index nominal uniquement, associations, propriétés, prix et contrôle visuel restant à intégrer. Reprendre p104 (PDF111). Campagne inchangée.

Lot 3 ingrédients p104–107 (PDF111–114) : 69 noms et raretés ajoutés, total 185 distincts, commit 6e1e248f916ef8da6d3adc64c677cc5d9e2f054b, relecture exacte. CI précédente 51552357972 réussie ; nouvelle CI []. Lewisie : rareté imprimée « Rares » normalisée R. Associations, propriétés, prix et contrôle visuel restant à intégrer. Reprendre p108 (PDF115). Campagne inchangée.

Lot 3 ingrédients p108–111 (PDF115–118) : 74 noms et raretés ajoutés, total 259 distincts, commit 05f41772f493992039f34db99fc116272aaca27a, relecture exacte. CI précédente 51552526933 réussie ; nouvelle CI []. Rareté « Rares » normalisée R. Associations, propriétés, prix et contrôle visuel restant à intégrer. Reprendre p112 (PDF119). Campagne inchangée.

Lot 3 ingrédients p112–114 (PDF119–121) : 51 entrées ajoutées, index nominal terminé, 310 noms distincts. Commit a71b1003073de73274e4853edf4913a4b7855e43, relecture exacte. CI précédente 51552707483 réussie ; nouvelle CI []. Prochaine étape : enrichir potions p83–95 avec effets mécaniques et associations aux ingrédients, puis propriétés/prix et contrôle visuel, raccord moteur. Ne pas utiliser index nominal seul pour les calculs. Campagne inchangée.

Lot 3 enrichissement : 31 effets de jeu p83–84 (PDF90–91) ajoutés à potions_reference.json, commit 2a28ec32c39597a7ad48f864c1a9cf438a6d45c1, relecture exacte. CI ingrédients 51552834570 réussie ; nouvelle CI []. Associations ingrédients et contrôle visuel restent à faire, aucun raccord moteur. Reprendre effets p85 (PDF92). Campagne inchangée.

Lot 3 : effets p85–87 (PDF92–94), 37 entrées enrichies, total 77 entrées avec effet (dont 9 préexistantes hors p83–87), 139 potions. Commit a6b436703e0b7b5de65c4009aed05b51569ad0b7, relecture exacte. CI précédente 51552991845 réussie ; nouvelle CI []. Reprendre p88 (PDF95), vérifier effets préexistants, associations et contrôle visuel avant raccord moteur. Campagne inchangée.

Lot 3 : effets p88–90 (PDF95–97), 36 entrées enrichies, total 113/139 avec effet. Commit a13c7f0d8e00a477c42c1f956052b40e1fcb38a3, relecture exacte. CI précédente 51553232519 réussie ; nouvelle CI [{"id":51553452938,"status":"queued","conclusion":null}]. Reprendre p91 (PDF98). Contrôle visuel, associations ingrédients, vérification des effets préexistants et raccord moteur restent à faire. Minimum des restaurations 1d4-2 à arbitrer, non modifié. Campagne inchangée.

Lot 3 : effets p91–93 (PDF98–100), 26 entrées enrichies, total 139/139 avec effet. Commit 59f539f446d3d332e2cb581ee008ce3eadc64fad, relecture exacte. CI précédente 51553452938 réussie ; nouvelle CI []. Prochaine étape : associations potions-ingrédients p83–93, contrôle des effets préexistants et visuel, puis propriétés/prix et raccord moteur. Divergence INT Conscience avec chapitre fabrication maintenue pour arbitrage. Campagne inchangée.

Lot 3 associations p83–85 (PDF90–92) : 43 potions, 196 mentions d'ingrédients dans ingredients_printed, alternatives et facultatifs conservés, doublon Bouse de dragon du Fertilisant conservé pour contrôle. Commit 714833a2cd399de55a42e274e04154f371e454a1, relecture exacte. CI précédente 51553616496 réussie ; nouvelle CI []. Rapprochement avec index, contrôle visuel et quantités non établies restent à traiter ; aucun usage moteur. Reprendre p86 (PDF93). Campagne inchangée.

Lot 3 associations p86–88 (PDF93–95) : 38 potions, 164 mentions ajoutées, total 81/139. Commit cbb8fe87b8a7a071c5697d4dba12fb7407724e53, relecture exacte. CI précédente 51553824757 réussie ; nouvelle CI []. Séparateur manquant Hippocampe volant / Œuf de Doxy interprété, « Mauve douche » conservé pour contrôle. Rapprochement index et contrôle visuel requis avant usage moteur. Reprendre p89 (PDF96). Campagne inchangée.

Lot 3 associations p89–91 (PDF96–98) : 35 potions, 178 mentions ajoutées, total 116/139. Commit 4b2be5f12b773146580a032c6ccadc6c47ed888f, relecture exacte. CI précédente 51554009067 réussie ; nouvelle CI []. Alternatives et ingrédients spéciaux conservés, variantes orthographiques Ciseburine/Cisburine et Armotentia à contrôler. Rapprochement index et contrôle visuel requis avant usage moteur. Reprendre p92 (PDF99). Campagne inchangée.

Lot 3 associations p92–93 (PDF99–100) : 23 entrées restantes, total 139/139 et 635 mentions (incluant variables et alternatives). Commit 0bf55818dd33a36da7173b04f63fb53e63a318b9, relecture exacte. CI précédente 51554203031 réussie ; nouvelle CI [{"id":51554407817,"status":"queued","conclusion":null}]. Prochaine étape : rapprochement exact puis normalisé des ingrédients avec les 310 entrées, isoler les ambiguïtés sans inventer de correspondance, contrôle visuel et raccord moteur. Campagne inchangée.

Lot 3 rapprochement : campaign/potion_ingredient_crosswalk.json créé, 635 mentions, 486 exactes, 37 normalisées, 112 non résolues. Sources identifiées par SHA, aucune correspondance approximative imposée. Commit 164c6a379d8ccfe1f5e9448370193bd6c407f478, relecture exacte. CI précédente 51554407817 réussie ; nouvelle CI [{"id":51554547476,"status":"queued","conclusion":null}]. Prochaine étape : contrôler les 112 mentions (pluriels, alternatives, préparations, ingrédients spéciaux) avec le PDF, puis contrôle visuel et raccord moteur. Campagne inchangée.

Lot 3 rapprochement lexical : 50 mentions supplémentaires candidates (pluriels, traits d'union), 62 non résolues, 523 exactes/normalisées inchangées. Candidats non validés sur PDF, aucune exploitation moteur. Commit 2de586d1fcc39514967d4f6c3206c056d589772c, relecture exacte. CI précédente 51554547476 réussie ; nouvelle CI []. Prochaine étape : contrôler sur PDF les 50 candidats et 62 autres mentions, alternatives et préparations, puis raccord moteur. Campagne inchangée.

Lot 3 contrôle textuel ingrédients p96–99 (PDF103–106) : 10 mentions candidates rapprochées d'intitulés vérifiés dans le catalogue, statut lexical_text_checked ; contrôle visuel et association par potion non validés. Comptages {"exact":486,"unresolved":62,"lexical_text_checked":10,"normalized":37,"lexical_candidate":40}. Commit 8e15dcc064a3fd64d207e691129876b054a9aacf, relecture exacte. CI précédente 51554698911 réussie. Reprendre p100 (PDF107) pour les candidats restants, puis ambiguïtés. Campagne inchangée.

Lot 3 contrôle textuel ingrédients p100–107 (PDF107–114) : 15 mentions candidates contrôlées, comptages {"exact":486,"unresolved":62,"lexical_text_checked":25,"normalized":37,"lexical_candidate":25}. Commit 168380f4213c0353f87c3bdb438269578008ab70, relecture exacte. CI précédente 51555109659 réussie. Reprendre p108 (PDF115), puis ambiguïtés et contrôle visuel. Aucun usage moteur ni changement campagne.

Lot 3 contrôle textuel ingrédients p108–114 (PDF115–121) : 18 mentions candidates contrôlées, comptages {"exact":486,"unresolved":62,"lexical_text_checked":43,"normalized":37,"lexical_candidate":7}. Commit 8ca09208722ebf09656a5c387ce342f8bb59a21e, relecture exacte. CI précédente 51555308918 réussie. Reprendre les candidats résiduels dans les pages antérieures (E), puis les 62 mentions non résolues et contrôle visuel. Aucun usage moteur ni changement campagne.

Lot 3 contrôle textuel p103–104 (PDF110–111) : 7 dernières variantes contrôlées, comptages {"exact":486,"unresolved":62,"lexical_text_checked":50,"normalized":37}. Commit 4e62919eb92c088e12d0b83aee3ea0ae65aa4515, relecture exacte. CI précédente 51555743075 réussie. Prochaine étape : classifier les 62 mentions non résolues, contrôler associations et visuels, puis raccord moteur. Aucun usage moteur ni changement campagne.

Lot 3 : 62 mentions non résolues classifiées sans substitution ni changement de statut : {"generic_or_missing":19,"alternative":9,"candidate_to_verify":12,"preparation":11,"special_or_variable":11}. Commit 504ec64f8fe8eaa3936369e0537a40e26159d0aa, relecture exacte. CI précédente 51556076657 réussie. Prochaine étape : vérifier candidats et préparations contre les associations imprimées, conserver alternatives et composants spéciaux sans consommation automatique, puis contrôle visuel et raccord moteur. Campagne inchangée.

Lot 3 : 23 mentions candidates/préparations contrôlées contre les index textuels des recettes et ingrédients : 22 candidats uniques documentés avec pages, 1 sans candidat unique. Statuts non résolus conservés, aucune substitution ni consommation automatique. Commit 093606be2826db7627a1009ebb4d5c220176a2cd, relecture exacte. CI précédente 51556238892 réussie. Prochaine étape : contrôle PDF des candidats et préparations, puis autres mentions et raccord moteur. Campagne inchangée.

Lot 3 : contrôle textuel PDF p98–103 (PDF105–110), 9 mentions documentées avec preuves ou divergences (Armoise/Occulus, Lethé/Conscience, Doxicide/Doxycide). Statuts inchangés, pas de contrôle visuel. Commit 04f9e39efcf0febe24c505cf4e81a76da13f14c1, relecture exacte. CI précédente 51556615460 réussie. Reprendre candidats p104–114 puis autres mentions et raccord moteur. Campagne inchangée.

Lot 3 : 13 candidats restants documentés sur PDF p104–114, contrôle textuel des 22 candidats terminé. Infusion de verveine distincte de Verveine (candidat erroné, correction à effectuer après vérification index). Préparations et facultatifs conservés, statuts inchangés. Commit e9d278f0e4c42613daf4c967f02e29879927d468, relecture exacte. CI précédente 51556836336 réussie. Prochaine étape : consolider décisions de rapprochement, autres mentions et contrôle visuel, puis raccord moteur. Campagne inchangée.

Lot 3 : 19 rapprochements documentaires consolidés parmi 22 contrôlés, infusion de verveine corrigée vers entrée p106, divergences conservées, statuts de consommation inchangés. Commit 5a2f7ef95484c6289d7e6a4f733bccc9fc49f408, relecture exacte. CI précédente 51557041629 réussie. Prochaine étape : 40 mentions restantes sans contrôle PDF individuel, puis contrôle visuel et raccord moteur. Campagne inchangée.

Lot 3 : 20 mentions supplémentaires contrôlées dans les recettes PDF p83–93, alternatives et composants spéciaux conservés sans substitution automatique. Commit 87928d8f0fb3cedf774b72ac7c62873f06de5e85, relecture exacte. CI précédente 51557263006 réussie. Restent 20 mentions sans contrôle individuel, contrôle visuel et raccord moteur. Campagne inchangée.

Lot 3 : 20 dernières mentions contrôlées dans le texte des recettes PDF p83–93. Les 635 mentions ont été examinées, sans assimilation automatique des composants génériques ou préparés. Commit 344cad5daedc36d47b3e456c407e484126d2b09f, relecture exacte. CI précédente 51557663311 réussie. Prochaine étape : contrôle visuel des tableaux et devises, puis raccord moteur ; divergences réservées aux arbitrages. Campagne inchangée.

Lot 3 : PDF original matérialisé et page 218 (PDF225) contrôlée visuellement. 42 tarifs apothicaire : 1 en Noises, 41 en Gallions. Commit 703c8f25a45502e586383c3a95d3faf40ba044b5, relecture exacte. CI précédente 51557908984 réussie. Reprendre PDF226–232 pour autres prix et devises, puis raccord moteur. Aucun changement campagne.

Lot 3 : contrôle visuel p219–220 (PDF226–227), 37 devises confirmées et 65 nouvelles lignes tarifaires, total 144. Prix composites, fourchettes et unités conservés, pas de débit automatique. Commit 74918ce8cfedb51417d8303aa02b9ace1f2550c1, relecture exacte. CI précédente 51558529154 réussie. Reprendre PDF228–232 et contrôler disponibilité chronologique avant raccord moteur. Campagne inchangée.

Lot 3 : PDF228–232 contrôlé textuellement : chapitre 32, pas de tarifs supplémentaires. Fin du catalogue p220, 144 lignes. Disponibilité chronologique des balais à confirmer par MJ, aucune date déduite du nom. Commit 9e3c6030d5b8167039385525cf5773286fc4b7bb, relecture exacte. CI 51563213538 réussie. Prochaine étape : audit et raccord moteur économique, tests de conversion et prix composites, sans mutation de campagne.

Lot 3 : engine/economy.py et tests/test_economy.py ajoutés, conversions exactes en noises, prix composites, quantités, fourchettes à confirmer et contrôle de solde sans mutation. Commits 7310bcb2c152fde79a9b5cb7dac6e132fc90650d et 0f34eda86827268d1a47fc6384b9f40750fa0ae7, relectures exactes. CI précédente 51565513645 réussie, nouvelle CI [[51566807916,"queued",null]]. Prochaine étape : confirmer CI, vérifier raccord transactionnel/CLI et solde rev40 sans le modifier, puis audit potions et autres mécaniques. Disponibilité et prix négociés restent du ressort MJ.

Lot 3 : CI 51566807916 réussie. CLI purchase_quote raccordée au registre resolve_once, calcul sans mutation, test de double application et réutilisation divergente. Commits 53082db45e6a387f2cb0e0b6b3c9ae88e53e0c2c et d5666dcddc417b13edbf14b814ef3861e1688272, relectures exactes. CI [[51567268161,"queued",null]]. Rev40 relue : 5G personnels et 10G recherche séparés, allocation 8G non confirmée. Le MJ vérifie compte, destination, autorisation et solde courant avant sauvegarde complète ; devis seul ne débite rien. Prochaine étape : confirmer CI, tester sauvegarde complète d'un achat fictif hors état actif, puis audit potions. Aucun changement campagne.

Lot 3 : test transactionnel achat fictif CI 51567493539 réussie. Ajout engine/potions.py et tests/test_potions.py : seuil compétence + malus signé + modificateur MJ, réutilisation jets ordinaires, calcul malus élixir éternel. Commits 6ee2190d9b099b5194508c93b005bec7f8d91df2 et 6667c86a04ace6088d6e4df1e7d608da34f31b63, relectures exactes. CI [[51567830334,"queued",null]]. Prochaine étape : confirmer CI, contrôler règles spécifiques critiques et doses p94–95, raccorder CLI et registre resolve_once ; compatibilité élixirs, ingrédients et apprentissage validés par MJ. Aucun changement campagne.

Lot 3 : CI 51567830334 réussie. Manuel p94–95 (PDF101–102) relu textuellement : 1–5 doses en général sans distribution imposée, potion parfaite maximise les variables même négatives, apprentissage scolaire automatique en fin de période, autonome avec jet. Ajout perfect_variable pour NdM+K et test, commits 91f983598521c8d3e8e346f96964991799828837 et 1de9fd9010c2eae5810894c1b7b9a3f951f97b33, relectures exactes. CI [[51568023844,"queued",null]]. Prochaine étape : confirmer CI et raccorder CLI/resolve_once, doses et effets fixes au jugement MJ, aucune consommation automatique. Campagne inchangée.

Lot 3 : CI 51568023844 réussie. Action CLI potion_check raccordée au ledger et resolve_once, validation avant jet, seuil partagé, test de rejeu et double application. Commits 28ce54d60, 9161a1dcb, 385772de5 relus exactement. CI [[51568281515,"queued",null]]. Prochaine étape : confirmer CI, tester CLI bout en bout et sauvegarde fictive de fabrication/apprentissage hors état actif, puis passer au lot 4. Quantités et effets fixes au jugement MJ, aucun débit automatique. Campagne inchangée.

Lot 3 : CI 51568281515 réussie. Test intégration fictif apprentissage/fabrication via resolve_once et prepare_complete, deux jets contrôlés, rejeu, application unique et cinq fichiers préparés sans mutation de campagne. Commit 639a0ac18a2fd9dd06d91d60f1678b2112d4d35a relu exactement. CI [[51568582421,"in_progress",null]]. Prochaine étape : confirmer CI, puis lot 4 audit dons, désavantages, prodiges et compétences p43–79. Test limité à la préparation de sauvegarde, pas de publication réelle ni de processus CLI externe. Révision 40 inchangée.

Lot 4 : CI lot 3 51568582421 réussie. Création campaign/traits_reference.json, 41 entrées p47–49 (PDF50–52), coûts signés et effets résumés, index partiel non exécutable. Commit 70f3f0dd659c9b6cfe5f6e04ff39dd01a603251a relu exactement. CI [[51570382299,"queued",null]]. Reprendre p43–46 puis p50–53, contrôle visuel, audit moteur et compétences p54–79. Arrondis XP à arbitrer. Aucun recalcul ni changement rev40.

Lot 4 : CI 51570382299 réussie. Traits p43–46 (PDF46–49) ajoutés, 80 entrées p44–49 au total, axiomes et budget création séparés. Divergence Animagus exemple -1/tableau -2, signes axiomes inversés par rapport aux coûts personnels : conserver pour arbitrage. Commit a58e6a261145d7a877b8bbe65d3aa09d085b55e0 relu exactement. CI [[51570585315,"queued",null]]. Prochaine étape p50–53 (PDF53–56), contrôle visuel puis compétences et audit moteur. Aucun recalcul rev40.

Lot 4 : CI 51570585315 réussie. Création campaign/creation_equipment_reference.json : 44 entrées p50–52 (11 balai, 10 familier, 23 objets), coûts de création séparés des prix. P53 lue, baguettes à poursuivre p54 et suivantes avant compétences (vérifier pagination réelle). Commit 0105c6b4bd9ccb42be41c0a9459b23b4ff9f0045 relu exactement. CI [[51570849799,"queued",null]]. Contrôle visuel restant, aucun effet automatique ni changement rev40.

Lot 4 : CI 51570849799 réussie. Baguettes PDF56–60 : campaign/wand_reference.json, 50 bois, 16 catégories de cœurs, 14 affinités, dimensions et flexibilité. Commit 279342155dd2a88e915402a04c5cb2a15218ccf6 relu exactement. CI []. Pagination imprimée incohérente, utiliser PDF. Réputations et calendrier celtique à compléter, contrôle visuel restant. PDF61 p54 lu : début compétences. Reprendre PDF62 et suivantes, puis audit moteur. Aucun recalcul rev40.

Lot 4 : campaign/skills_reference.json créé, PDF62–66, 43 entrées catégorisées, règles secourisme, langues, options, vol et formation spécifique. Commit 1cb4f82b7e34ff41f5e620d883264edeaa2fe955 relu exactement. CI [[51571451328,"queued",null]]. Reprendre PDF61 pour compléter le début, puis PDF67 et suivantes pour compétences spécifiques et expérience. Surcharge et manœuvre héroïque à vérifier visuellement. Référentiel partiel non exécutable, rev40 inchangée.

Lot 4 : CI 51571451328 réussie. Compétences PDF61–70, 57 entrées, création, maîtrises et mentorat indexés. Divergences base scolaire p62 et gain mentorat p63 réservées aux arbitrages. Commit 67bba55a11dd78fa156b624b05ac32e47929635a relu exactement. CI [[51571668547,"queued",null]]. Reprendre PDF71 et suivantes : expérience, progression et prodiges, puis audit moteur. Contrôle visuel restant, aucun changement rev40.

Lot 4 : CI 51571668547 réussie. Experience et lecture PDF71–74 indexées dans campaign/experience_reference.json, commit ff8fb33c2ab735c1ffb6fcddc2f75d55c1383664 relu exactement. CI [[51572132302,"queued",null]]. Arrondis des tiers à arbitrer si non établis, contrôle visuel restant. Reprendre PDF75 et suivantes, catalogue ouvrages et prodiges, puis audit moteur. Rev40 inchangée.

Lot 4 : CI 51572132302 réussie. Catalogue ouvrages campaign/books_reference.json créé, 21 entrées p68 PDF75, temps et bonus indexés, prix et disponibilité à vérifier. Commit fd7c184a44e0913d3d4763e7bfb42ca2c721df34 relu exactement. CI []. PDF76–78 consultées partiellement (sortie tronquée), reprendre PDF76 puis suivantes pour indexation complète. Aucun effet automatique ni changement rev40.

Lot 4 : CI 51572347069 réussie. Ouvrages p69 PDF76 : 20 entrées ajoutées, total 41, temps et bonus indexés, volumes séparés dans la règle de lecture. Commit e458271e357a368ff5bd596f62f1b1c30766c48a relu exactement. CI [[51572552791,"queued",null]]. Reprendre PDF77 et suivantes. Prix, arrondis et disponibilité chronologique à vérifier, aucun effet automatique ni changement rev40.

Lot 4 : CI 51572552791 réussie. Ouvrages p70 PDF77 : 18 entrées ajoutées, total 59, temps et bonus indexés, conditions de lecture intégrale et temps supplémentaires conservés. Commit 178b181d7b8f64f9ebb9bc95f305b566c7c8e191 relu exactement. CI [[51573075992,"queued",null]]. Reprendre PDF78 et suivantes. Prix et contrôle visuel, arrondis et disponibilité chronologique restent à vérifier. Aucun effet automatique ni changement rev40.

Lot 4 : CI 51573075992 réussie. Ouvrages p71 PDF78 : 19 entrées ajoutées, total 78, temps et bonus multiples, apprentissages et temps supplémentaires conservés. Commit cab7eab62d22c25372f612b162b072f5c0a11283 relu exactement. CI [[51573338104,"queued",null]]. Reprendre PDF79 et suivantes. Prix, contrôle visuel, arrondis et disponibilité chronologique restent à vérifier. Aucun effet automatique ni changement rev40.

Lot 4 : CI 51573338104 réussie. Ouvrages p72 PDF79 : 21 entrées ajoutées, total 99, séries et durées par volume conservées. Commit 27537286e0c10e0c77e60993fb6f8c9764e4e850 relu exactement. CI []. Reprendre PDF80 et suivantes. Prix, contrôle visuel, arrondis et disponibilité chronologique restent à vérifier. Aucun effet automatique ni changement rev40.

Lot 4 : CI 51573572927 réussie. Ouvrages p73 PDF80 : 21 entrées ajoutées, total 120. Deux Cicatrices de Salem du même auteur avec bonus et durées divergents conservées pour arbitrage. Ouvrages postérieurs à 1982 signalés, aucune disponibilité automatique. Commit 568c1df25accc421798d21e3128174983aa89971 relu exactement. CI [[51574981175,"queued",null]]. Reprendre PDF81 et suivantes. Prix, contrôle visuel, arrondis et chronologie restent à vérifier. Aucun changement rev40.

Lot 4 : CI 51574981175 réussie. Ouvrages p74 PDF81 : 19 entrées ajoutées, total 139. Bonus conditionnel de pouvoir, apprentissages et durées supplémentaires conservés. Commit 93b8b0748c528eb8e96900806c5322a3d7809a9e relu exactement. CI [[51575265995,"queued",null]]. Reprendre PDF82 et suivantes. Prix, contrôle visuel, arrondis et chronologie restent à vérifier. Aucun changement rev40.

### Point de reprise — réinitialisation de conversation (24/12/2026)

Lot 4 en cours. Catalogue des ouvrages : 139 entrées, jusqu'à p74 incluse. Dernier commit catalogue 93b8b0748c528eb8e96900806c5322a3d7809a9e ; CI [[51575265995,"completed","success"]]. Reprendre PDF82 (p75) et suivantes, par lots aussi larges que vérifiables, terminer ouvrages puis prodiges et audit du moteur existant. Vérifier prix visuellement, arrondis, chronologie et divergences sans activation automatique. Poursuivre ensuite les lots restants du plan accéléré, arbitrages interactifs en fin de migration, intégrité rev40 et validation runtime. Lire ce README à chaque reprise, contrôler commits et CI, actualiser le point de reprise. PDF officiels Geek-It v1.12 dans la Bibliothèque ChatGPT. GPT MJ, Python calculs et persistance, aucune suringénierie. Aucun changement de fiction, de règles ni de résultats historiques ; aucune reprise du jeu avant validation explicite.

Lot 4 : CI 51575265995 confirmée réussie. Ouvrages p75–76 (PDF82–83) : 40 entrées ajoutées, total 179. Durées par volume et bonus conditionnels conservés, prix non validés. Commit e7ec5f524aa0fc4d7c0560b078421850a51565b8, relecture exacte. CI [[51576649885,"queued",null]]. Nouveau point de reprise : PDF84 (p77), terminer ouvrages puis prodiges et audit moteur. Rev40 inchangée.

Lot 4 : CI 51576649885 réussie. Catalogue ouvrages terminé en indexation initiale p77–79 (PDF84–86), 51 entrées ajoutées, total 230. Manuels, révisions, ouvrages interdits et restrictions de vente indexés. Prix non validés, auteurs et détails descriptifs non exhaustifs, contrôle visuel global et chronologie à compléter. Commits et CI : [["b1b184871abe1711b70eb7e04464eb27a40acbf9",[[51576883090,"completed","success"]]],["1342b1f658dcdc13574dcc3d9c58634852cac5dc",[[51576912715,"in_progress",null]]]]. Relectures exactes. PDF87 ouvre le chapitre héroïsme : prochaine étape audit fougue et prodiges selon plan, puis audit moteur. Rev40 inchangée.

Lot 4 : CI 51576912715 confirmée réussie. Audit statique fougue contre Geek-It v1.12 p80 (PDF87), engine/fougue.py et tests/test_fougue.py : plafond, inversion, dépense préalable, choix, gain conditionnel hors combat et signalement échec présents ; A6/A7 conservés. Vérifier en audit runtime le raccord du signal d'échec aux conséquences MJ et l'unicité des opérations. engine/prodigies.py relève du protocole privé de campagne, à comparer à sa source avant validation ; ne pas confondre avec le chapitre officiel héroïsme. PDF88–90 : début potions, rareté et tableau ; prochaine étape vérifier couverture du référentiel potions existant puis prodiges et audit moteur. Aucun changement mécanique ni rev40.

Lot 4 : contrôle structurel du référentiel potions existant : 139 entrées, répartition {"83":14,"84":17,"85":12,"86":14,"87":11,"88":13,"89":12,"90":11,"91":12,"92":12,"93":11}, règles p94–95 présentes. Entrées sans effet ou ingrédients : 0. Ne pas reconstruire le catalogue ; validation exhaustive contre PDF et règles introductives p81–82 restant à faire. CI du commit README 1cacda8 : aucun run retourné. Prochaine étape audit prodiges contre protocole campagne, puis audit moteur ; rev40 inchangée.

Lot 4 : audit statique engine/prodigies.py et tests/test_prodigies.py contre 09 §17.1 : seuils d100, exception Gryffondor, cible totale, places max(0,cible-présents), transition confirmée et d2 conformes. Le module pur ne garantit pas seul unicité des tirages, effectifs compatibles, activation à rentrée effective ni persistance : contrôler ces raccords en audit runtime sans rejouer les tirages historiques. CI du commit documentaire 2f26813 : aucun run, README hors filtres tests.yml. Prochaine étape audit moteur et raccords transactionnels. Aucun changement rev40 ni arbitrage.

Audit moteur transactionnel (partie 1) : operations, complete_save, save, session, git_publish et school_transition relus. Identité/signature, conservation des jets et opérations, marqueur d'application, contrôle HEAD et relecture commit présents. prepare_new_year ne raccorde pas prodigies ; prévoir raccord explicite avec cohortes et registre, sans tirage historique. Vérifier également l'adaptateur réel de publication et le parcours runtime, pas seulement les fonctions injectées. Prochaine étape : audit CLI/cohortes/prodigies et tests d'intégration, puis correction ciblée. Audit statique partiel, aucun nouveau test exécuté, rev40 inchangée.

## Plan de finalisation consolidé — 24/12/2026

Ordre de reprise prioritaire (remplace les anciens points de reprise, sans effacer leur historique) :
1. Raccord transactionnel prodiges/cohortes/transition annuelle, puis autres manques mécaniques bloquants. Prochain Go : implémenter et tester, pas répéter l'audit statique. Aucun tirage historique.
2. Contrôle ciblé des référentiels officiels existants, compléter les lacunes utiles, centraliser les divergences ; ne pas reconstruire les catalogues.
3. Comparaison sémantique intégrale rev40 et candidats PJ/PNJ, échéances et registres ; inconnues conservées.
4. Interface MJ unifiée et sauvegarde réelle, réutiliser les modules existants.
5. Recette isolée de sessions complètes, reprise, concurrence, confidentialité, latence et Instant.
6. Arbitrages interactifs utilisateur, corrections et tests associés.
7. Audit final, CI, validation explicite utilisateur, instructions projet et bascule.

Dernières CI consultées : 51576912715, 51576883090, 51576649885, toutes réussies. Les audits documentaires ultérieurs ne déclenchent pas la CI. Aucun raccord prodiges supplémentaire encore implémenté. Chaque lot doit produire un résultat vérifiable, commits et tests lorsque du code change. Aucun changement de fiction ni activation rev40. Pas de suringénierie : GPT arbitre et raconte, Python calcule et persiste.

Lot 1 : planificateur privé de renouvellement futur ajouté, jets identifiés et rejouables sans nouveau tirage, capacité des cohortes explicites, historique 1983 bloqué. Tests synthétiques ajoutés. Reste raccord à prepare_new_year et validation des candidats contre registre, puis CI et recette. Rev40 inchangée.

Lot 1 (suite) : raccord prepare_new_year au planificateur privé (0b5df57), test transactionnel et anti-rejeu ajouté (2ae6958). Écritures relues. Validation CI à confirmer ; reste contrôle des candidats contre le registre et confidentialité des sorties runtime. Rev40 inchangée.

Lot 1 : contrôle obligatoire des identités et cohortes actives pour les candidats nommés, tests synthétiques ajoutés. CI à confirmer. Reste provenance du registre runtime, effectifs et confidentialité. Rev40 inchangée.

Lot 1 : CI 51580786042 réussie. Séparation du résultat général de rentrée et du résultat prodiges conservé exclusivement dans les opérations privées ; test de non-divulgation ajouté. Reste raccord du registre immuable et justification des effectifs, puis CI. Rev40 inchangée.

Lot 1 : provenance SHA du registre actif contrôlée à la rentrée, rejet des registres non chargés ou issus d'un autre HEAD avant tirage. Tests synthétiques ajoutés ; CI à confirmer. La complétude du registre et la justification des effectifs restent à traiter. Rev40 inchangée.

Lot 1 : éligibilité explicite des candidats exigée via le fait actif prodigy_eligible=true, avec test de rejet si absent. Commit f7e955b relu exactement. CI [[51581657420,"queued",null]]. Reste justification des effectifs incluant PJ, complétude du registre et recette runtime. Rev40 inchangée.

Lot 1 : CI 51581657420 réussie. Contrôle des effectifs continuants contre résultat annuel appliqué, PJ inclus si fait prodigy=true établi, exclusion des sortants et doublons, source documentaire obligatoire. Commit 0ee49b7, trois fichiers relus exactement. CI [[51581866932,"queued",null]]. Reste vérifier complétude effective des données annuelles et du registre (une citation ne suffit pas à prouver exhaustivité), puis recette. Rev40 inchangée.

Lot 1 : CI 51581866932 réussie. Contrôle croisé des prodiges établis du registre chargé contre la transition annuelle, test des omissions et contradictions. Reste garantir le chargement exhaustif des dossiers actifs via adaptateur runtime (lot 4), sans inventer les élèves inconnus. CI du nouveau commit à confirmer. Rev40 inchangée.

Lot 1 : CI 51582188069 réussie (83003a2). Lot 2 : index transversal campaign/arbitration_index.json créé, reliant le registre bestiaire et les notes historiques des référentiels. Index préparatoire non exécutable ; vérifier les sources et individualiser les décisions au lot 6. Prochain Go : compléter les lacunes documentaires prioritaires (prix/devises et règles introductives potions), sans reconstruire les catalogues. Rev40 inchangée.

Lot 2 : introduction potions p81–82 (PDF88–89) vérifiée visuellement et indexée dans potions_reference.json, sans modifier les 139 recettes ni transformer les pistes MJ en droits automatiques. Commit dc44b3461c2b9695c7cf2fa8d4f2237f49256eb3, relecture exacte. CI index arbitrages : [[51582446041,"completed","success"]]. Catalogue prix existant : 144 entrées, répartition {"218":42,"219":48,"220":54} ; contrôle structurel uniquement. Prochain Go : vérifier les lacunes prix/devises contre PDF, puis lot 3. Rev40 inchangée.

## Point de reprise prioritaire — 24/12/2026

Lot 1 : raccord prodiges validé par CI 51582188069 ; exhaustivité du chargement actif à vérifier au lot 4. Lot 2 en cours : index arbitrages (31 cas bestiaire, 11 autres domaines), introduction potions p81–82 indexée, 139 recettes conservées, 144 prix déjà structurés. Dernier commit de données dc44b3461c2b9695c7cf2fa8d4f2237f49256eb3 ; CI [[51582657117,"completed","success"]]. Prochain Go : contrôler les prix/devises et lacunes contre les PDF officiels, sans reconstruire les catalogues, puis comparer intégralement rev40 aux candidats structurés (lot 3). Ensuite interface MJ et sauvegarde réelle (4), recette isolée (5), arbitrages interactifs (6), audit et validation explicite (7). Lire README et vérifier HEAD/CI à chaque reprise ; produire des modifications vérifiables plutôt que répéter les audits. GPT narrateur/MJ, Python mécaniques et persistance. Aucun changement de fiction, aucun tirage historique, aucune reprise du jeu avant validation explicite. Rev40 autoritative.

## Point de reprise prioritaire — 24/12/2026

- Lot 1 : raccord mécanique prodiges terminé, CI 51582188069 réussie ; exhaustivité du registre actif et recette réelle reportées aux lots 4–5.
- Lot 2 en cours : index arbitrages créé (31 cas bestiaire, 11 autres domaines), CI 51582446041 réussie ; introduction potions p81–82 indexée, commit dc44b3461c2b9695c7cf2fa8d4f2237f49256eb3, CI [[51582657117,"completed","success"]].
- Prochain Go : contrôler les 144 prix et devises existants contre les pages imprimées 218–220 (PDF225–227), corriger uniquement les écarts attestés, puis clôturer le contrôle ciblé des référentiels en distinguant les lacunes non bloquantes à consulter à l'usage.
- Ensuite : lot 3 comparaison sémantique rev40 et candidats ; lot 4 interface MJ et sauvegarde réelle ; lot 5 recette isolée ; lot 6 arbitrages interactifs ; lot 7 audit final et validation explicite.
- Lire ce README à chaque reprise, travailler directement sur main, vérifier écritures et CI. Aucun tirage historique, changement de fiction ou activation de la révision 40. PDF officiels en Bibliothèque ChatGPT. GPT MJ, Python mécaniques et persistance. Ne pas reprendre le jeu avant validation explicite.


## Sources PDF centralisées — 24/12/2026
12 PDF importés et rangés dans [sources/INDEX.md](sources/INDEX.md). Consulter cet index en priorité pour localiser les originaux ; Bibliothèque ChatGPT en repli si lecture binaire impossible. Écart de 1 document avec l'inventaire initial à vérifier. Le lot 2B reste à valider ; aucune modification de l'état actif.


## Lot 2B — contre-vérification terminée (24/12/2026)
144 entrées tarifaires conformes aux pages imprimées 218–220 (42/48/54), y compris devises, composants et unités ; aucune correction de montant. Manuel local vérifié identique au blob Git 7d546647fbb6663e8a0af536d91e3933d73a1587. Le 13e PDF manquant est non bloquant (décision joueur). Aucun run push trouvé pour le commit de rangement 0fab1baba ; dernière CI observée 51582657117 réussie sur dc44b346. Prochain Go : lot 2C, contrôle ciblé des référentiels, puis 2D–2E. Révision 40 inchangée.


## Lot 2C — contrôle structurel ciblé (24/12/2026)
17 référentiels JSON lus et parsés ; bilan et limites dans [LOT_2C_AUDIT.md](LOT_2C_AUDIT.md). Contrôle structurel terminé, collation exhaustive et raccords sémantiques non attestés. Prochain Go : 2D, consolidation des arbitrages et lacunes, puis 2E. Révision active inchangée.


## Point de reprise prioritaire — clôture documentaire lot 2

Lots 2A–2D réalisés dans leur périmètre ciblé. [File préparatoire](campaign/arbitration_queue.json) : 31 cas bestiaire et 59 entrées hors bestiaire, non exécutables, doublons liés à rapprocher au lot 6. [Bilan](LOT_2_CLOSURE.md). 2E : CI finale à confirmer avant clôture technique. Prochain Go : vérifier CI puis lot 3 (comparaison sémantique rev40/candidats). Aucun changement de fiction ni activation. Lots 4–7 inchangés.

## Point de reprise prioritaire — lot 3E (24/12/2026)

Consolidation documentaire du lot 3 : [LOT_3_CLOSURE.md](LOT_3_CLOSURE.md). Réserves PNJ conservées sans invention ; rapprochement des deux noms complets via 08. CI de consolidation à vérifier avant clôture technique. Prochain Go : vérifier CI, puis lot 4 (interface MJ, chargement actif exhaustif et sauvegarde réelle). Rev40 inchangée, candidats non autoritatifs, aucun jeu avant validation explicite.

## Lot 4A — chargement MJ (24/12/2026)

Ajout de engine/mj_context.py et tests/test_mj_context.py : lecture des documents de base et transactionnels au même SHA, contrôle du statut actif et de la révision, aucun candidat activé, checkpoint joueur minimal. CI à vérifier. Prochain Go : 4B, registre PNJ actif (aucun fichier npc_records actuellement présent), provenance et ambiguïtés ; puis 4C–4E. Le scénario actif doit encore être raccordé. Rev40 inchangée.

## Lots 4A–4B — raccord documentaire (24/12/2026)
4A : scénario annuel sélectionné depuis l'en-tête actif, chargé au même SHA, test de source manquante ajouté. 4B : index privé documentaire de 57 identités, citations vérifiées dans 05/09, blobs enregistrés, identifiants distincts. Les 57 profondeurs sont non établies : aucune activation mécanique ni attribution arbitraire de profondeur. Le registre runtime et son exhaustivité restent à finaliser après qualification des profils, sans inventer de valeurs. CI non vérifiée. Rev40 inchangée.

## Lot 4B — qualification et registre (24/12/2026)
57 fiches privées créées à partir de l'index documentaire rev40 : 5 A, 19 B, 33 C. Profondeurs éditoriales évolutives, aucune statistique inventée. Chargeur exhaustif load_campaign_registry ajouté ; raccord bootstrap MJ, validation de provenance à l'exécution et CI restent à vérifier. Les fiches A ne sont pas encore mécaniquement complètes. Rev40 inchangée.

## Lot 4B — raccord bootstrap MJ
Le contexte MJ charge le registre privé au même SHA, contrôle la révision, les blobs documentaires et les citations. Le checkpoint joueur reste limité à la révision et au SHA. Tests ajoutés ; CI et recette sur les 57 fiches réelles à confirmer. Le manifeste rev40 devra être actualisé lors des futures sauvegardes modifiant ses sources. Aucune activation ni modification de fiction.

## Lot 4B — synchronisation des sauvegardes
CI raccord initial 51623579620 réussie. Le chemin run_transaction synchronise le manifeste dans le même commit que les documents actifs, valide les citations avant publication et refuse les transitions invalides. Une citation supprimée nécessite une réconciliation explicite des fiches ; aucune invention automatique. Test sur registre réel et révision suivante simulée ajouté ; CI à confirmer. Révision active inchangée.

## Lot 4C — interface MJ–Python
Adaptateur transactionnel MJ, visibilité explicite, projection joueur séparée, refus des contextes périmés et des actions privées exposées. Voir [contrat](MJ_INTERFACE.md). CI à confirmer ; callbacks Git réels et recette aux lots 4D–4E. Révision 40 inchangée.

## Lot 4D — transport Git réel
CI 4C réussie. Adaptateur REST et tests ajoutés. Essai réel des primitives Git sur branche isolée : cinq fichiers vérifiés, arbre inchangé. Voir [rapport](LOT_4D.md). CI du nouveau code et recette intégrale restent à vérifier. Rev40 intacte.

## Lot 4E — recette intégrée
CI 4D réussie. Tests transverses ajoutés dans `tests/test_lot4e_integration.py`. Voir [rapport](LOT_4E.md). CI 4E à vérifier ; recette sur données réelles et réseau Python restent ouvertes. Rev40 inchangée.

## Point de reprise prioritaire — lot 5
Recette REST réelle réussie (CI 51624781070), non-régression 51624780852 réussie. Voir [clôture technique](LOT_5_CLOSURE.md). Rev40 intacte ; branche recette-lot5 non canonique, ne jamais fusionner. Prochain Go : lot 6, individualiser et dédupliquer les arbitrages, présenter les choix au joueur sans décision automatique. Lot 7 : vérifier déclenchement GPT, latence interactive et limites de couverture, validation explicite avant reprise.

## Lot 6 — préparation des arbitrages
90 entrées rapprochées en 87 fiches provisoires, trois liens explicites ou thématiques (lévitation, INT Conscience, arrondis XP). Les liens thématiques doivent être confirmés avant décision ; scinder les fiches composites et vérifier les sources. Module engine/arbitration.py : enregistrement explicite non exécutable. Aucun choix enregistré, aucune règle modifiée. Prochain Go : revue des sources et préparation des options par groupes, puis validation interactive.

## Lot 6 — regroupements proposés
Voir [recommandations](campaign/arbitration_recommendations.json). 90 entrées ramenées à 69 questions provisoires, deux rapprochements de continuité. Aucun arbitrage appliqué ; cas composites conservés individuellement. Vérification PDF directe restante, puis validation interactive. Rev40 inchangée.

### Lot 6 — deuxième regroupement
57 questions provisoires. Clarification joueur DUEL-004 : La préparation des première et deuxième années est théorique et ne suffit pas au +1 annuel d’initiative. Une pratique personnelle effective (entraînement pratique ou duels personnels) est nécessaire ; le MJ apprécie la régularité pour PJ et PNJ. Aucun bonus automatique ni changement rétroactif. Le barème croissant reste à arbitrer séparément. Contrôle PDF et raccord moteur restant ; aucune modification de l’état actif.

### Lot 6 — séparation des contrôles documentaires
51 questions provisoires, 6 groupes transférés en contrôle documentaire (non résolus, à réintroduire si ambiguïté réelle). Fonction duel_practice_eligible et tests ajoutés ; aucun bonus appliqué, raccord transactionnel et barème restant.

### Lot 6 — quatrième tri
42 questions provisoires ; 9 entrées supplémentaires orientées vers contrôle documentaire (classification, chronologie, transcription, règles scolaires). Aucun arbitrage validé automatiquement. CI du commit 65cad2b réussie (51626415833). Les contrôles PDF restent ouverts.

### Lot 6 — comparaison PDF, première passe
Extraction Actions 51626766986 exploitée. Deux sous-types corrigés dans spells_reference.json ; constats et ambiguïtés conservés dans campaign/arbitration_pdf_review.json. Revue partielle, aucune activation ni modification de la révision 40. Prochaine étape : compléter les contrôles documentaires et consolider les cartes d’arbitrage.

### Lot 6 — seconde passe documentaire
23 anomalies couvertes par les constats cumulés de la revue PDF (dont divergences réelles). Quatre contrôles documentaires ciblés restent sans extrait probant : SORT-015, SORT-021, ECOLE-003, LIVRE-002. CI précédente 51627144553 réussie. Aucun changement de campagne ni activation mécanique.

### Lot 6 — clôture de la revue documentaire ciblée
27/27 anomalies ciblées examinées, extraction finale 51627470400 réussie. SORT-015 reste un arbitrage mécanique ; SORT-021 cible non renseignée ; ECOLE-003 notation imprimée confirmée ; LIVRE-002 disponibilité conditionnelle par ouvrage. Revue documentaire close, sans activation. Prochaine étape : consolider le questionnaire et les recommandations, puis validation explicite. Révision 40 inchangée.

### Lot 6 — consolidation finale
Registre de référence du questionnaire : campaign/arbitration_final.json. 42 questions, 31 anomalies sorties du questionnaire, 59 anomalies couvertes par les questions ; 90 identifiants couverts exactement une fois. Les recommandations ne sont pas des décisions. Aucun changement moteur ou campagne. Prochaine étape : questionnaire interactif et confirmation explicite.

### Lot 6 — décisions du joueur
33 recommandations confirmées, 9 reportées. Registre 12a37e2 vérifié inchangé. Décisions dans campaign/arbitration_decisions.json, non appliquées ; G8 valide une démarche de vérification, pas une caractéristique. Les politiques conditionnelles ne sont pas des règles exécutables sans preuve complémentaire. Prochaine étape : résoudre les reports et préparer intégration testée. Campagne non activée.

### Lot 6 — approfondissement des reports
Neuf propositions affinées dans campaign/arbitration_deferred_review.json ; trois nécessitent encore vérification source ciblée. Les 33 décisions confirmées et les neuf reports restent inchangés. Aucun changement moteur ou campagne.

### Lot 6 — clôture décisionnelle
42/42 arbitrages confirmés, aucun report. Le joueur délègue les arbitrages ultérieurs au MJ selon ses recommandations (24/12/2026). Les trois réserves documentaires des propositions affinées restent des garde-fous techniques, pas des questions à resoumettre. Les décisions restent non appliquées jusqu'au raccord testé ; aucune modification rétroactive ni activation de la campagne. Prochaine étape : intégration des décisions et audit lot 7.

### Lot 6 — intégration mécanique partielle
Audit 51629012618 réussi. Colle confirmée, Brouillard valeurs FE confirmées sans affectation certaine, Animagus coût 2 retenu comme décision de campagne non vérifiée dans le passage extrait. Calculs purs et tests ajoutés; raccordement aux actions transactionnelles et autres décisions encore à vérifier. Révision active inchangée.

Lot 6 : CI 51629265269 réussie. Action privée `arbitrated_effect` raccordée au registre transactionnel existant, sans nouveau dé ni activation de campagne. Les paramètres restent à attester par le MJ; les décisions contextuelles et le chargement du registre restent à consolider.

Lot 6 : CI 51629469104 réussie. Registre des 42 arbitrages chargé au SHA du contexte MJ, contrôle de concordance et protocole contextuel. Activation interdite avant lot 7. CI du raccordement final à vérifier ; les réserves documentaires restent explicites.

## Point de reprise prioritaire — lot 7

# Lot 7 — audit de préparation

Base auditée : 309fb3cb73f4a2b890f3fa86321de926b7b7abf2. CI 51629634842 réussie. Recette REST isolée lot 5 : 51624781070 réussie (173 s), non-régression 51624780852 réussie.

- Documents 05/06/09 comparés au commit add3762 : identiques.
- Registre : 57 identités indexées, non exhaustif de tous les PNJ ; compléter les profils selon les enjeux, sans inventer de faits historiques.
- Arbitrages : 42 décisions, 0 reports ; politiques conditionnelles à interpréter et sources à vérifier.
- Défaut bloquant : les instructions projet actuelles routent encore vers la Bibliothèque et non GitHub. Préparer remplacement.
- Défaut bloquant : le connecteur GitHub seul ne lance pas directement Python. La recette REST ne démontre pas l'appel GPT interactif. Tester un chemin d'exécution réellement accessible et la sauvegarde/relecture avant activation.
- Les tests ne prouvent pas la collation exhaustive des PDF ni une session narrative complète. Ne pas fusionner recette-lot5.

Statut : audit initial réalisé, activation NON autorisée. Prochain travail : recette du déclenchement GPT et instructions projet révisées ; validation explicite du joueur après contrôle.

### Lot 7 — instructions et déclenchement
Instructions GitHub révisées dans campaign/01_INSTRUCTIONS_PROJET.md. Sonde CLI déclenchée depuis GPT sur recette-lot7, commit a11e583191229ae218ba2b95dfb15749fb3a696c ; résultat à contrôler. Aucune activation.

### Lot 7 — résultat de la sonde
Run 51629951399, job 159586552454 : succès. CLI seuil 66, jet 19, rejeu identique. Sonde isolée sans écriture de campagne. Reste à valider un canal transactionnel interactif utilisable en partie ; la sonde ne le remplace pas. Instructions courtes à coller : INSTRUCTIONS_CHATGPT.md. Activation non autorisée.

### Lot 7 — instructions renforcées
Instructions projet : 7815 caractères, consultation GitHub obligatoire à chaque tour, routage contextuel, incarnation et autonomie. Index 00 débarrassé des identifiants Bibliothèque obsolètes. Activation inchangée.

## Recette finale — 24/12/2026
CI 51630838787 réussie. Joueur confirme installation des instructions renforcées. Recette réelle déclenchée depuis GPT sur recette-finale-lot7, commit ef955b8b15e6fb07e0e9800fee1d2ca2818b4d67 : bootstrap rev40, 57 PNJ, 42 arbitrages, résolution publique/privée, rejeu, application atomique et relecture rev41 isolée. Résultat à vérifier. Ne jamais fusionner cette branche. Canal interactif réutilisable non encore validé ; aucune activation de main.

## Résultat final de la recette
Run 51631048745, job 159590146727 : succès de la transaction réelle isolée. Run 51631048553 : 209 tests réussis. Les trois blobs canoniques 05/06/09 sont identiques à la révision 40. Recette technique validée. Réserve : le connecteur ne fournit pas de déclenchement workflow réutilisable direct ; les tests ont été déclenchés par commit sur branche isolée. Un canal interactif de production reste à établir, notamment pour la confidentialité des résultats et la latence. Ne pas activer main ni fusionner les branches de recette. Ne pas assimiler cette validation technique à une session narrative complète.

## Point de reprise actuel — Python local
Architecture approuvée par le joueur : modules récupérés au SHA GitHub, exécution Python temporaire, stockage permanent exclusivement GitHub. Actions réservées aux tests. Recette Actions 51633260585 réussie, écriture isolée local-probe commit 5677140 vérifiée ; cette écriture seule ne démontre pas une exécution Python locale ni une transaction complète. Prochaine étape : exécuter effectivement le moteur local, préparer et publier une transaction isolée via le connecteur, relire et vérifier le rejeu. Ne pas activer main avant validation explicite. Instructions courtes : INSTRUCTIONS_CHATGPT.md.
