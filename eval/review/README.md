# Relecture du jeu de test

`eval/testset.draft.jsonl` est un **brouillon** : 57 questions (52 avec réponse, 5 sans réponse
dans le corpus) préparées par l'assistant. Tant qu'une question n'a pas été relue ici, elle reste
`draft` et les métriques calculées dessus sont marquées comme provisoires.

## Comment les libellés ont été produits

1. Les questions couvrent les 7 documents et trois styles : `analyst` (question d'analyste),
   `behaviour` (description d'un comportement, comme les requêtes que l'agent enverra) et `legal`.
2. Pour chaque question, les candidats ont été rassemblés par **pooling** (`python -m eval.pool_candidates`) :
   top-10 des quatre modes de recherche + tous les chunks contenant des mots-clés choisis à la main.
3. Chaque candidat a été lu ; un passage est « attendu » si un analyste le citerait pour répondre,
   quelle que soit la source (un article UE peut répondre à une question formulée en termes FATF).
4. Chaque passage attendu garde un extrait exact (`evidence`), vérifié automatiquement.
5. Six passages ont été ajoutés **après** avoir vu les résultats du système (colonne `notes`) : ce
   sont des considérants pertinents oubliés au premier passage. C'est signalé pour que tu puisses
   juger s'ils doivent rester.

## Ce que tu dois faire

1. Ouvre `testset_review.md` (dans VS Code : clic droit → *Open Preview*). Pour chaque question tu
   vois le texte complet des passages attendus, puis les autres passages bien classés et non étiquetés.
2. Ouvre `testset_review.csv` dans Excel et remplis, ligne par ligne :

   | Colonne | Valeur |
   |---|---|
   | `verdict` | `OK` si les passages attendus sont justes et complets ; `EDIT` pour les corriger ; `DROP` si la question est mauvaise |
   | `corrected_chunk_ids` | seulement pour `EDIT` : la liste complète des bons ids, séparés par `;` |
   | `comment` | facultatif |

   Pour une question « sans réponse » (`u01`…`u05`), `OK` signifie « je confirme qu'aucun passage
   n'y répond ». Si tu trouves un passage qui y répond, mets `EDIT` avec son id.
3. Enregistre le CSV (garde le format CSV, séparateur `;`), puis :

   ```bash
   python -m eval.review apply        # crée eval/testset.jsonl
   python -m eval.retrieval_eval      # métriques sur les questions validées uniquement
   ```

Tu peux relire en plusieurs fois : les lignes sans verdict restent `draft`.

## Critères pour juger

- Le passage **répond-il** à la question (pas seulement « parle du même sujet ») ?
- Manque-t-il un passage qui répond aussi bien que ceux retenus ?
- La question est-elle claire et réaliste pour un analyste AML ?
