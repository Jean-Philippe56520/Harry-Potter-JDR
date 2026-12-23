"""Adaptateur de sauvegarde Git, sans dependance externe.
Les fonctions injectees doivent utiliser le depot prive et verifier les erreurs.
"""
def publish(tx, *, head, tree, commit, move, read):
    if head()!=tx.expected_head:
        raise RuntimeError("Conflit de revision")
    entries=[{"path":p,"mode":"100644","type":"blob","content":s} for p,s in tx.files.items()]
    tree_sha=tree(tx.expected_head,entries)
    commit_sha=commit(tree_sha,tx.expected_head,"Sauvegarde "+tx.operation_id)
    if not move(commit_sha,tx.expected_head):
        raise RuntimeError("Publication refusee")
    for path,content in tx.files.items():
        if read(commit_sha,path)!=content:
            raise RuntimeError("Verification apres publication echouee")
    return commit_sha
