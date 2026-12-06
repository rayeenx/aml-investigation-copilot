# Relecture de la fidélité des arguments (phase 5)

Les garde-fous garantissent déjà que chaque citation existe et que l'extrait est recopié mot pour mot.
Ici, la question est différente : **est-ce que l'extrait et les faits cités soutiennent vraiment ce que dit
l'argument ?**

Un LLM-juge a noté tous les arguments. Ta relecture d'un échantillon de 30 arguments sert à mesurer si on peut
faire confiance à ce juge. Tant qu'elle n'est pas faite, les résultats de fidélité restent marqués « provisoires »
dans le README.

## Ce que tu dois faire

1. Ouvre `faithfulness_review.md` (dans VS Code : clic droit puis *Open Preview*). Pour chaque argument, tu vois
   l'affirmation, les faits chiffrés qu'elle utilise et les extraits cités. Le verdict du juge est caché exprès.
2. Ouvre `faithfulness_review.csv` dans Excel. Dans la colonne `human_label`, écris un de ces trois mots :

   | Valeur | Quand |
   |---|---|
   | `soutenu` | tout ce que dit l'argument découle des extraits et des faits |
   | `partiel` | le fond est juste, mais l'argument va trop loin (formulation trop forte, déduction ajoutée) |
   | `non_soutenu` | les extraits ou les faits ne disent pas ça, ou disent le contraire |

   Pour un argument **à décharge** présenté comme une hypothèse (« peut correspondre à… »), mets `soutenu` si les
   faits la rendent plausible : on ne demande pas de la prouver.
   La colonne `comment` est facultative.
3. Enregistre en CSV (séparateur `;`), puis lance :

   ```bash
   python -m eval.faithfulness report
   python -m scripts.update_readme
   ```

## Conseils

- Ne regarde que ce qui est affiché : les faits sont exacts (calculés par le code), la question est seulement
  le lien entre l'affirmation et ces éléments.
- Un argument du type « cette transaction présente l'indicateur X » est `soutenu` si l'extrait décrit bien X
  **et** si les faits montrent bien X. Si l'extrait décrit autre chose que ce que montrent les faits, c'est
  `non_soutenu`.
- Sois aussi strict que tu le serais en relisant le rapport d'un collègue avant de l'envoyer.
