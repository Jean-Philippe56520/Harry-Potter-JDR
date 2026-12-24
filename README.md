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
