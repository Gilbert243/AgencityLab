# Preuves légères et reproduction — qualification de terrain C4

Les deux dépôts publics ont été consultés en Git sur les commits ci-dessous ; aucun gros corpus ni fichier d'instrument n'est redistribué ici. Les métadonnées sont publiques et réduites aux informations utiles. Aucun jeton, identifiant privé ou chemin d'environnement personnel n'est nécessaire.

## TSS corrigé

```sh
git clone --depth=1 https://github.com/sbthuijsman/JDEDS_TSS.git tss
git -C tss rev-parse HEAD # 4ace1dedd582d4aa7ec7f86d44a601f8e2c1fabf
python audit_tss.py tss > tss-reproduction.txt
cmp tss-reproduction.txt tss-audit.txt
```

Python 3.12, NumPy et SciPy. Le script calcule métadonnées, tailles, empreintes et nombre d'éléments non nuls dans les masques sélectionnés. Il ne lance aucun algorithme tiers ni nouvelle synthèse. La comparaison a réellement donné code retour 0 (sortie identique). Le dépôt contient 296 959 672 octets de .mat ; 48 fichiers seulement inspectés au niveau des en-têtes, dont 36 au niveau des petits masques et deltas ciblés. `tss-audit.txt` constitue la preuve, sans duplication des .mat. L'ancienne erreur de benchmark a été corrigée dans cet exact commit.

## Figshare (Paulsen, Bense & van Hecke)

```sh
curl -fsSL https://api.figshare.com/v2/articles/28856705
curl -fsSL 'https://api.figshare.com/v2/projects/127250/articles?page_size=50'
curl -fsSL https://api.figshare.com/v2/articles/17081375
curl -fsSL https://api.figshare.com/v2/articles/17081378
```

Sorties JSON allégées : informations bibliographiques, fichiers publics, URLs, tailles/digests annoncés. Les API de métadonnées ont effectivement répondu. Ne pas confondre empreinte déclarée et fichier vérifié : le tableur Paulsen n'a pas été téléchargé correctement (timeout, fichier vide sur lien alternatif, HTTP403 à l'URL de fichier annoncée). Les CSV de Bense n'ont pas été téléchargés. Il est inutile de répéter les échecs en boucle. Aucune lecture d'octets n'est revendiquée pour ces archives.

## Données instrumentales Kamp

```sh
git clone --depth=1 --filter=blob:none --no-checkout https://github.com/kampleon/Sequence_robot.git sequence
git -C sequence rev-parse HEAD # 83aaa40e6824641343b1c6c6ebd55e39b9a6b08d
git -C sequence ls-tree -r --name-only HEAD | awk -F/ '{print $1}' | sort | uniq -c
p='1unit/1unit_MB.is_tcyclic_Exports/1unit_MB_1.txt'
git -C sequence ls-tree -r HEAD -- "$p"
git -C sequence show "HEAD:$p" | sha256sum
git -C sequence show "HEAD:$p" | head -3
```

Vérification réelle des colonnes d'un fichier texte public d'essai et de son empreinte, conservées dans `sequence-audit.txt`. Aucun code ou dispositif exécuté, aucun calcul de performance, aucune donnée binaire audio/vidéo consultée. 

## Fichiers conservables

README, audit_tss.py, tss-audit.txt, sequence-audit.txt, paulsen-figshare-metadata.json, bense-figshare-project-metadata.json, bense-17081375.json, bense-17081378.json et SHA256SUMS. Aucun corpus original lourd, ni logs de téléchargement bruités. Les licences originals des données restent celles des dépôts.
