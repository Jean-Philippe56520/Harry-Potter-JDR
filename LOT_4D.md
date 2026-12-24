# Lot 4D — transport GitHub

CI 4C : 51624098362 réussie. Essai réel du transport via connecteur GitHub sur validation-lot-4d : commit 2b9b45973de0a58718ccba4ae4fe5bbc1b90f8ab, cinq fichiers relus à l'identique, arbre inchangé. Aucun jet ni modification de fiction.

Adaptateur Python GitHubTransport : token fourni par l'environnement appelant, jamais stocké dans le dépôt. Passer **git.callbacks() à resolve_for_mj ou run_transaction. Utiliser une branche isolée jusqu'à validation lot 7. Le test réel via connecteur valide les primitives Git, pas l'exécution réseau du module Python. Le déplacement REST non forcé et le contrôle du parent protègent contre les avancées concurrentes normales ; ne pas réécrire les branches. Recette intégrale avec conséquences et reprise après erreur au lot 4E/5.
