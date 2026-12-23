# Sauvegarde du MJ — protocole technique

Statut : migration en cours. Ne pas reprendre la campagne depuis GitHub avant validation finale.

1. Lire le SHA courant de main et les cinq fichiers au meme SHA.
2. Charger les registres prives. Utiliser un identifiant stable par operation.
3. Resoudre via engine.operations.resolve_once. Conserver le resultat avant narration. Ne jamais regenerer un jet historique.
4. Appliquer les consequences une seule fois, puis marquer l'operation appliquee. Ne pas marquer une operation non appliquee.
5. Preparer les cinq fichiers avec engine.complete_save.prepare_complete. Le journal reste append-only.
6. Recuperer le SHA de l'arbre du commit attendu (distinct du SHA du commit).
7. Creer un arbre Git a partir de cet arbre, contenant les cinq fichiers prepares.
8. Creer un commit dont le parent est le SHA attendu.
9. Publier sur main avec update_ref, expected_sha=SHA attendu, force=false. Ne jamais forcer.
10. En cas de refus, relire la branche et les registres; ne pas relancer les des ni reappliquer les consequences. Suspendre si le resultat initial est indisponible.
11. Relire les cinq fichiers au SHA publie et comparer exactement les contenus. Ne confirmer la sauvegarde qu'apres verification.

Les cinq fichiers sont campaign/05_ETAT_ACTUEL.md, campaign/06_JOURNAL.md, campaign/09_CHRONIQUE_MJ.md, campaign/private/rolls.json et campaign/private/operations.json.

Ne jamais exposer les registres prives ou la chronique MJ au joueur.

## Verification reelle
Branche test-sauvegarde-atomique : publication de cinq fichiers fictifs en un commit 8d6a7c9b6fd6e06c0a2b1587864343e85322665b. Une tentative ulterieure avec un SHA attendu obsolete a ete refusee et la branche est restee au meme commit. Aucun document de campagne modifie.

## Limites restantes
Le raccordement complet du moteur a ce protocole et la reprise apres interruption avant publication restent a tester. Le registre ne reconstitue pas les jets historiques anterieurs a la migration.
