＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝初期のプッシュまでの流れ＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝

●Gitの初期化
git init

●ステージングエリア（コミット対象）に追加
git add.

●コミット
git commit -m "first commit"

●mainブランチの名前を変更
git branch -M main

●リモートリポジトリのURLを登録
git remote add origin https://github.com/ユーザー名/リポジトリ名.git

●プッシュ
git push origin 　ブランチ名


＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝ブランチの切り替え＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝
●git switch -c 新しいブランチ名


＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝マージ手順＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝

１．mainブランチに移動

２．リモートリポジトリの最新版を取得
git pull origin main

３．ブランチをmainブランチにマージ
git merge ブランチ名

４．プッシュ

５．ブランチ削除（ローカル）
git branch -d ブランチ名

６．ブランチ削除（リモート）
git push origin --delete ブランチ名