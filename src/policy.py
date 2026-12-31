"""Policy, terms, deletion and support text. '# ' starts a section, '- ' a list item, '1. ' a step."""
MAIL='happymaker2026tw@gmail.com'
G='https://policies.google.com/privacy'
P='https://policies.google.com/technologies/partner-sites'
H='https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement'
F='https://firebase.google.com/support/privacy'

PRIVACY={
'zh':f'''這份政策說明「便便小偷」（Poop Thief，Android 套件名稱 app.poopthief.mobile）和本網站如何處理你的資料。重點是：薪資和如廁紀錄預設只留在你的手機，我們看不到；只有你自己開啟 Google 雲端存檔，才會離開手機。

App 目前尚未公開上架。這份政策適用於測試版和之後的公開版。

# 只存在你手機裡的資料
不登入也能完整遊玩。以下資料存在你的裝置上：
- 你填的暱稱（可留空）、薪資、工時和幣別
- 如廁紀錄：開始時間、長度、大號或小號、換算金額
- 每日任務的進度和你選的答案，包括心情題
- 偷薪幣、造型、成就和設定

桌面小工具只顯示角色、計時狀態和台詞，不顯示薪資或帳號。

# 你開啟 Google 雲端存檔時
這是選用功能。使用 Google 登入後，我們透過 Google Firebase 處理：
- 帳號資料：Google 帳號的電子郵件、姓名、大頭照網址和帳號識別碼，用來確認存檔屬於你
- 完整存檔：上一節列出的內容，包含薪資與如廁紀錄，用來備份和換手機時還原

登入後存檔會自動同步。其他玩家讀不到你的存檔。開發者有管理資料庫的技術權限，只會為了處理你的要求、排除故障或法律要求而使用。

如廁紀錄可能被視為健康相關資料。不想上傳的話，不要登入即可，遊戲功能不受影響。

# 廣告
Android 版可以自願看廣告換偷薪幣。你按下按鈕之前，不會載入廣告。廣告由 Google AdMob 提供，它可能收集：
- IP 位址，並用來推估大略位置
- 廣告 ID 等裝置識別碼
- 你與廣告的互動，以及當機和效能診斷

這些資料用於投放廣告、衡量成效和防止詐騙。我們不會把薪資、如廁紀錄、心情答案、暱稱或帳號傳給廣告服務。

每次開啟 Android 版時，App 會連線到 Google，更新廣告同意狀態，並確認是否需要詢問你。這時不會載入廣告，也不會顯示視窗。連線會讓 Google 取得 IP 位址和裝置資訊。你第一次按下看廣告的按鈕時，如果當地法律要求，會先顯示 Google 的同意視窗。不同意也能正常玩遊戲。之後你仍可自願看廣告領獎勵，這些廣告不會個人化。需要提供選擇的地區，可隨時到「設定 → 廣告隱私選項」更改。你還可以在 Android 設定中重設或刪除廣告 ID。測試版只播 Google 測試廣告。

看看 [Google 如何使用合作夥伴網站或 App 的資料]({P})。

# 備份與分享
匯出備份或分享戰績圖片，都由你自己操作，並由你決定傳到哪裡。未加密的備份檔看得到薪資和紀錄，請妥善保管，或在匯出時設定密碼。

# 我們不做的事
- 不販售、也不公開你的薪資、如廁紀錄或帳號資料
- 不使用這些資料投放廣告
- App 和本網站都沒有加裝我們自己的流量分析工具

# 保存多久、怎麼刪除
- 手機上的資料：保留到你刪除為止。在「設定 → 備份與資料管理 → 清除本機資料」刪除，或解除安裝 App。
- 雲端資料：保留到你要求刪除為止。登出不會刪除雲端存檔，請依[刪除帳號與資料](@delete)的步驟申請，我們會在 30 天內完成。
- 客服信件：處理完你的問題後，可以要求我們刪除。

# 誰會處理資料
- Google Firebase：登入與雲端存檔。[隱私說明]({F})
- Google AdMob：廣告。[隱私權政策]({G})
- GitHub Pages：代管本網站，可能記錄訪客的 IP 位址。[隱私聲明]({H})

這些服務可能在你所在國家以外的地方處理資料。資料傳輸使用 HTTPS 加密，但沒有任何方式能保證絕對安全。

# 你的權利
你可以要求查看、更正、匯出或刪除資料，也可以撤回同意。依你所在地的法律，你可能還有其他權利，例如向當地的資料保護機關申訴。來信即可，我們不會因此影響你使用遊戲。

歐洲經濟區、英國和瑞士的處理依據：雲端存檔是依你的要求提供服務，其中可能涉及健康的紀錄依你的同意處理；廣告依你的同意。

# 兒童
這款遊戲以 18 歲以上的上班族為對象，不是為兒童或青少年設計，我們也不會刻意收集未滿 18 歲者的資料。家長或監護人若發現孩子提供了資料，請聯絡我們刪除。

# 本網站
本網站不使用 Cookie，也沒有廣告。首頁收據上的金額只在你的瀏覽器裡計算，不會傳出去。

# 政策更新
內容改變時，我們會更新本頁和日期。重大改變會在 App 內另外通知。

# 聯絡我們
便便小偷開發者：[{MAIL}](mailto:{MAIL})''',
'en':f'''This policy explains how Poop Thief (便便小偷, Android package app.poopthief.mobile) and this website handle your data. In short: your pay and bathroom records stay on your phone by default, where we cannot see them. They leave your phone only if you turn on Google cloud save.

The app has not been publicly released yet. This policy covers test versions and the later public release.

# Data that stays on your phone
You can play everything without signing in. This is stored on your device:
- The nickname you enter (optional), pay, working hours and currency
- Bathroom records: start time, duration, poop or pee, and the converted amount
- Daily task progress and the answers you pick, including the mood question
- Coins, outfits, achievements and settings

Home screen widgets show only the character, timer status and a short line. They never show your pay or account.

# If you turn on Google cloud save
This is optional. After you sign in with Google, we process the following through Google Firebase:
- Account data: your Google account email, name, profile picture URL and account identifier, to confirm which save is yours
- Your full save: everything listed in the section above, including pay and bathroom records, to back it up and restore it on another phone

Once you are signed in, the save syncs automatically. Other players cannot read it. The developer has technical access to manage the database and uses that access only to handle your requests, troubleshoot problems or comply with the law.

Bathroom records may be considered health-related data. If you do not want to upload them, simply do not sign in. The game works the same.

# Ads
On Android you can choose to watch an ad for coins. No ad is loaded before you tap the button. Ads come from Google AdMob, which may collect:
- Your IP address, also used to estimate your general location
- Device identifiers such as the advertising ID
- How you interact with ads, plus crash and performance diagnostics

This is used to serve ads, measure them and prevent fraud. We never send your pay, bathroom records, mood answers, nickname or account to the ad service.

Each time you open the Android version, the app contacts Google to update your ad consent status and check whether it needs to ask you. No ad is loaded and nothing is shown at that point. Google receives your IP address and device information through this connection. The first time you tap to watch an ad, a Google consent message appears first if local law requires it. You can decline and still play the full game. You can still choose to watch ads for rewards, and those ads will not be personalized. Where a choice is required, you can change it at any time under Settings → Ad privacy choices. You can also reset or delete the advertising ID in Android settings. Test versions show only Google test ads.

See [how Google uses data from sites or apps that use its services]({P}).

# Backups and sharing
You start every backup export and result image yourself, and you decide where they go. An unencrypted backup shows your pay and records. Keep it safe, or set a password when you export.

# What we do not do
- We do not sell or publish your pay, bathroom records or account data
- We do not use that data for advertising
- We have not added analytics tools of our own to the app or this website

# How long we keep data, and how to delete it
- On your phone: until you delete it. Use Settings → Backups & data → Clear local data, or uninstall the app.
- In the cloud: until you ask us to delete it. Signing out does not delete the cloud save. Follow the steps in [Delete account and data](@delete) and we will finish within 30 days.
- Support emails: once your question is resolved, you can ask us to delete them.

# Who processes the data
- Google Firebase: sign-in and cloud save. [Privacy information]({F})
- Google AdMob: ads. [Privacy policy]({G})
- GitHub Pages: hosts this website and may log visitor IP addresses. [Privacy statement]({H})

These services may process data outside your country. Data is sent over encrypted HTTPS, though no method is completely secure.

# Your rights
You can ask to see, correct, export or delete your data, and you can withdraw consent. Depending on where you live, you may have further rights, such as complaining to your data protection authority. Just email us. It will not affect your use of the game.

Legal bases in the EEA, the UK and Switzerland: cloud save is a service you request, and any health-related records in it are processed with your consent. Ads rely on your consent.

# Children
This game is made for working adults aged 18 and over. It is not directed at children or teenagers, and we do not knowingly collect data from anyone under 18. If you are a parent or guardian and your child has given us data, contact us and we will delete it.

# This website
This website uses no cookies and shows no ads. The amount on the home page receipt is calculated in your browser and is not sent anywhere.

# Changes
When this policy changes, we update this page and its date. We will also announce major changes in the app.

# Contact
Poop Thief developer: [{MAIL}](mailto:{MAIL})''',
'fr':f'''Cette politique explique comment Poop Thief (便便小偷, nom de package Android app.poopthief.mobile) et ce site traitent vos données. En bref : votre salaire et vos passages aux toilettes restent par défaut sur votre téléphone, où nous ne pouvons pas les voir. Ils n’en sortent que si vous activez la sauvegarde Google.

L’application n’est pas encore publiée. Cette politique couvre les versions de test et la future version publique.

# Données qui restent sur votre téléphone
Vous pouvez profiter de tout le jeu sans vous connecter à un compte. Sont enregistrés sur votre appareil :
- Le pseudo que vous saisissez (facultatif), le salaire, les horaires et la devise
- Les passages aux toilettes : heure de début, durée, grosse ou petite commission, et montant converti
- La progression des défis du jour et vos réponses, y compris la question d’humeur
- Les pièces, les tenues, les trophées et les réglages

Les widgets affichent seulement le personnage, l’état du chrono et une courte phrase. Ils ne montrent ni salaire ni compte.

# Si vous activez la sauvegarde Google
Cette fonction est facultative. Après connexion avec Google, nous traitons via Google Firebase :
- Données de compte : adresse e-mail, nom, URL de la photo de profil et identifiant du compte Google, pour savoir quelle sauvegarde est la vôtre
- Votre sauvegarde complète : tout ce qui figure dans la section précédente, y compris le salaire et les passages aux toilettes, pour la conserver et la restaurer sur un autre téléphone

Une fois connecté, la synchronisation est automatique. Les autres joueurs ne peuvent pas lire votre sauvegarde. Le développeur dispose d’un accès technique à la base et ne s’en sert que pour traiter votre demande, corriger une panne ou respecter une obligation légale.

Les passages aux toilettes peuvent être considérés comme des données liées à la santé. Si vous ne souhaitez pas les envoyer, ne vous connectez pas : le jeu fonctionne de la même façon.

# Publicité
Sur Android, vous pouvez choisir de regarder une pub pour gagner des pièces. Aucune pub n’est chargée avant que vous touchiez le bouton. Les pubs viennent de Google AdMob, qui peut collecter :
- Votre adresse IP, utilisée aussi pour estimer votre position générale
- Des identifiants de l’appareil, comme l’identifiant publicitaire
- Vos interactions avec les pubs, ainsi que des diagnostics de plantage et de performance

Ces données servent à diffuser et mesurer les pubs et à prévenir la fraude. Nous n’envoyons jamais au service publicitaire votre salaire, vos passages aux toilettes, vos réponses d’humeur, votre pseudo ou votre compte.

À chaque ouverture de la version Android, l’application contacte Google pour mettre à jour l’état de votre consentement publicitaire et vérifier s’il faut vous le demander. Aucune pub n’est chargée et rien ne s’affiche à ce moment-là. Google reçoit alors votre adresse IP et des informations sur l’appareil. La première fois que vous choisissez de regarder une pub, un message de consentement de Google s’affiche d’abord si la loi locale l’exige. Vous pouvez refuser et profiter de tout le jeu. Vous pourrez toujours choisir de regarder une pub pour une récompense ; ces pubs ne seront pas personnalisées. Là où un choix est requis, vous pouvez le modifier à tout moment dans Réglages → Choix de confidentialité des pubs. Vous pouvez aussi réinitialiser ou supprimer l’identifiant publicitaire dans les paramètres Android. Les versions de test n’affichent que des pubs de test Google.

Voir [comment Google utilise les données des sites et applications partenaires]({P}).

# Sauvegardes et partage
Vous lancez vous-même chaque export et chaque partage d’image, et vous choisissez la destination. Une sauvegarde non chiffrée montre votre salaire et vos passages. Gardez-la en lieu sûr ou définissez un mot de passe à l’export.

# Ce que nous ne faisons pas
- Nous ne vendons et ne rendons publics ni votre salaire, ni vos passages, ni vos données de compte
- Nous n’utilisons pas ces données pour la publicité
- Nous n’avons intégré aucun outil d’analyse qui nous soit propre, ni dans l’application ni sur ce site

# Durée de conservation et suppression
- Sur votre téléphone : jusqu’à ce que vous les supprimiez. Réglages → Sauvegardes et données → Effacer les données locales, ou désinstallez l’application.
- Dans le cloud : jusqu’à votre demande de suppression. Se déconnecter ne supprime pas la sauvegarde. Suivez les étapes de [Supprimer le compte et les données](@delete) ; nous terminons sous 30 jours.
- E-mails d’assistance : une fois votre question résolue, vous pouvez nous demander de les supprimer.

# Qui traite les données
- Google Firebase : connexion et sauvegarde. [Informations de confidentialité]({F})
- Google AdMob : publicité. [Règles de confidentialité]({G})
- GitHub Pages : héberge ce site et peut enregistrer l’adresse IP des visiteurs. [Déclaration de confidentialité]({H})

Ces services peuvent traiter des données hors de votre pays. Les données sont chiffrées pendant leur transmission (HTTPS), mais aucune méthode ne garantit une sécurité absolue.

# Vos droits
Vous pouvez demander l’accès, la rectification, l’export ou la suppression de vos données, et retirer votre consentement. Selon votre lieu de résidence, vous pouvez avoir d’autres droits, comme saisir l’autorité de protection des données (en France, la CNIL). Écrivez-nous : cela n’affectera pas votre utilisation du jeu.

Bases légales dans l’EEE, au Royaume-Uni et en Suisse : la sauvegarde est un service que vous demandez, et les données éventuellement liées à la santé qu’elle contient sont traitées avec votre consentement. La publicité repose sur votre consentement.

# Enfants
Ce jeu s’adresse aux adultes qui travaillent, âgés de 18 ans et plus. Il n’est pas destiné aux enfants ni aux adolescents, et nous ne collectons pas sciemment les données de personnes de moins de 18 ans. Parents ou tuteurs, si votre enfant nous a transmis des données, contactez-nous pour les supprimer.

# Ce site
Ce site n’utilise pas de cookies et n’affiche pas de pub. Le montant du ticket de la page d’accueil est calculé dans votre navigateur et n’est envoyé nulle part.

# Modifications
En cas de changement, nous mettons à jour cette page et sa date. Les changements importants seront aussi annoncés dans l’application.

# Contact
Développeur de Poop Thief : [{MAIL}](mailto:{MAIL})''',
'ja':f'''このポリシーは、Poop Thief（便便小偷、Android パッケージ名 app.poopthief.mobile）と本サイトでのデータの取り扱いを説明します。要点は次のとおりです。給料とトイレの記録は、既定では端末内だけに保存され、開発者には見えません。Google クラウドセーブを有効にした場合に限り、端末の外へ送信されます。

アプリはまだ一般公開されていません。このポリシーは、テスト版と今後の公開版に適用されます。

# 端末内だけに保存されるデータ
ログインしなくても、すべて遊べます。次のデータは端末に保存されます。
- 入力したニックネーム（任意）、給料、勤務時間、通貨
- トイレの記録：開始時刻、長さ、大・小の種類、換算額
- 毎日のミッションの進行状況と、気分の質問を含む回答
- コイン、衣装、実績、設定

ホーム画面のウィジェットには、キャラクター、計測状態、短いセリフだけを表示します。給料やアカウントは表示しません。

# Google クラウドセーブを有効にした場合
この機能は任意です。Google でログインすると、Google Firebase を通じて次のデータを処理します。
- アカウント情報：Google アカウントのメールアドレス、名前、プロフィール画像の URL、識別子。どのセーブがあなたのものかを確認するために使います
- セーブデータ全体：給料とトイレの記録を含む、上記のすべて。バックアップと別の端末での復元に使います

ログイン後は自動で同期されます。他のプレイヤーは読めません。開発者にはデータベースを管理する技術的な権限がありますが、ご依頼への対応、不具合の修正、法的義務の履行のためにのみ使用します。

トイレの記録は、健康に関するデータとみなされる場合があります。送信したくない場合は、ログインしないでください。ゲームは同じように遊べます。

# 広告
Android 版では、希望する場合だけ広告を見てコインを受け取れます。ボタンを押すまで広告は読み込まれません。広告は Google AdMob が提供し、次の情報を収集することがあります。
- IP アドレス（おおよその位置の推定にも使用）
- 広告 ID などの端末識別子
- 広告への操作、クラッシュや性能の診断情報

これらは広告の配信、効果測定、不正防止に使われます。給料、トイレの記録、気分の回答、ニックネーム、アカウントを広告サービスへ送ることはありません。

Android 版を開くたびに、Google に接続して広告の同意状況を更新し、同意の確認が必要かどうかを調べます。この時点では広告を読み込まず、同意画面も表示しません。この通信により、Google は IP アドレスと端末情報を受け取ります。初めて広告を見るボタンを押したとき、現地の法律で必要な場合は、先に Google の同意画面を表示します。同意しなくてもゲームはすべて遊べます。その後も、希望すれば広告を見て報酬を受け取れます。その広告はパーソナライズされません。選択の提供が必要な地域では、「設定 → 広告のプライバシー設定」でいつでも変更できます。Android の設定で広告 ID をリセットまたは削除することもできます。テスト版では Google のテスト広告だけを表示します。

[Google サービスを使用するサイトやアプリから収集した情報の Google による使用]({P})もご覧ください。

# バックアップと共有
バックアップの書き出しと結果画像の共有は、ご自身の操作で行い、送り先もご自身で選びます。暗号化していないバックアップでは給料と記録が見えます。安全に保管するか、書き出すときにパスワードを設定してください。

# 行わないこと
- 給料、トイレの記録、アカウント情報を販売も公開もしません
- これらのデータを広告に使用しません
- アプリと本サイトに、独自のアクセス解析ツールを入れていません

# 保存期間と削除方法
- 端末内：削除するまで保存されます。「設定 → バックアップとデータ管理 → 端末のデータを消去」で削除するか、アプリをアンインストールしてください。
- クラウド：削除を依頼されるまで保存されます。ログアウトしてもクラウドのセーブは消えません。[アカウントとデータの削除](@delete)の手順でご依頼ください。30 日以内に完了します。
- お問い合わせメール：解決後に削除を依頼できます。

# データを処理する事業者
- Google Firebase：ログインとクラウドセーブ。[プライバシー情報]({F})
- Google AdMob：広告。[プライバシーポリシー]({G})
- GitHub Pages：本サイトのホスティング。訪問者の IP アドレスを記録することがあります。[プライバシーに関する声明]({H})

これらのサービスは、お住まいの国の外でデータを処理することがあります。通信は HTTPS で暗号化しますが、完全に安全な方法はありません。

# あなたの権利
データの開示、訂正、書き出し、削除を依頼でき、同意も撤回できます。お住まいの地域の法律により、監督機関への申し立てなど、ほかの権利がある場合もあります。メールでご連絡ください。それによってゲームの利用が制限されることはありません。

EEA、英国、スイスでの法的根拠：クラウドセーブはご希望に応じて提供するサービスであり、健康に関する可能性のある記録は同意に基づいて処理します。広告は同意に基づきます。

# お子様について
このゲームは 18 歳以上の働く大人に向けたものです。お子様や 10 代の未成年の方を対象としておらず、18 歳未満の方のデータを意図的に収集することもありません。お子様がデータを提供したことに気づいた保護者の方は、ご連絡ください。削除します。

# 本サイト
本サイトは Cookie を使用せず、広告もありません。トップページのレシートの金額はブラウザ内だけで計算し、どこにも送信しません。

# ポリシーの変更
内容を変更した場合は、このページと日付を更新します。重要な変更はアプリ内でもお知らせします。

# お問い合わせ
Poop Thief 開発者：[{MAIL}](mailto:{MAIL})''',
'ko':f'''이 방침은 Poop Thief(便便小偷, Android 패키지 이름 app.poopthief.mobile)와 이 웹사이트가 데이터를 어떻게 처리하는지 설명합니다. 요점은 이렇습니다. 급여와 화장실 기록은 기본적으로 휴대폰에만 저장되며 개발자는 볼 수 없습니다. Google 클라우드 저장을 켠 경우에만 휴대폰 밖으로 전송됩니다.

앱은 아직 정식 출시되지 않았습니다. 이 방침은 테스트 버전과 이후의 정식 버전에 적용됩니다.

# 휴대폰에만 저장되는 데이터
로그인하지 않아도 모든 기능을 즐길 수 있습니다. 다음 데이터는 기기에 저장됩니다.
- 입력한 닉네임(선택), 급여, 근무 시간, 통화
- 화장실 기록: 시작 시각, 소요 시간, 큰일·작은일 구분, 환산 금액
- 오늘의 미션 진행 상황과 기분 질문을 포함한 답변
- 코인, 의상, 업적, 설정

홈 화면 위젯에는 캐릭터, 타이머 상태, 짧은 대사만 표시되며 급여나 계정은 표시되지 않습니다.

# Google 클라우드 저장을 켠 경우
선택 기능입니다. Google로 로그인하면 Google Firebase를 통해 다음을 처리합니다.
- 계정 정보: Google 계정의 이메일, 이름, 프로필 사진 주소, 계정 식별자. 어느 저장 데이터가 본인 것인지 확인하는 데 사용합니다
- 전체 저장 데이터: 급여와 화장실 기록을 포함해 앞 절에 적은 모든 내용. 백업하고 다른 휴대폰에서 복원하는 데 사용합니다

로그인하면 자동으로 동기화됩니다. 다른 플레이어는 이용자의 저장 데이터를 읽을 수 없습니다. 개발자는 데이터베이스를 관리할 기술적 권한이 있으며, 요청 처리, 오류 해결, 법적 의무 이행을 위해서만 사용합니다.

화장실 기록은 건강 관련 데이터로 간주될 수 있습니다. 전송을 원하지 않으면 로그인하지 마세요. 게임은 똑같이 이용할 수 있습니다.

# 광고
Android 버전에서는 원할 때만 광고를 보고 코인을 받을 수 있습니다. 버튼을 누르기 전에는 광고를 불러오지 않습니다. 광고는 Google AdMob이 제공하며 다음을 수집할 수 있습니다.
- IP 주소(대략적인 위치 추정에도 사용)
- 광고 ID 등 기기 식별자
- 광고와의 상호작용, 비정상 종료 및 성능 진단 정보

이 정보는 광고 게재, 성과 측정, 부정행위 방지에 사용됩니다. 급여, 화장실 기록, 기분 답변, 닉네임, 계정은 광고 서비스에 보내지 않습니다.

Android 버전을 열 때마다 앱이 Google에 연결해 광고 동의 상태를 업데이트하고 동의를 물어야 하는지 확인합니다. 이때는 광고를 불러오지 않고 동의 화면도 표시하지 않습니다. 이 연결로 Google은 IP 주소와 기기 정보를 받습니다. 광고 보기 버튼을 처음 누를 때 현지 법으로 필요하면 Google 동의 화면이 먼저 나타납니다. 동의하지 않아도 게임을 모두 즐길 수 있습니다. 그 뒤에도 원하면 광고를 보고 보상을 받을 수 있으며, 이때 광고는 맞춤형으로 제공되지 않습니다. 선택권 제공이 필요한 지역에서는 ‘설정 → 광고 개인정보 설정’에서 언제든지 바꿀 수 있습니다. Android 설정에서 광고 ID를 재설정하거나 삭제할 수도 있습니다. 테스트 버전은 Google 테스트 광고만 표시합니다.

[Google 서비스를 사용하는 사이트 또는 앱의 정보를 Google이 사용하는 방식]({P})을 확인하세요.

# 백업과 공유
백업 내보내기와 결과 이미지 공유는 직접 실행하며, 보낼 곳도 직접 정합니다. 암호화하지 않은 백업에서는 급여와 기록이 보입니다. 안전하게 보관하거나 내보낼 때 비밀번호를 설정하세요.

# 하지 않는 일
- 급여, 화장실 기록, 계정 정보를 판매하거나 공개하지 않습니다
- 이 데이터를 광고에 사용하지 않습니다
- 앱과 이 웹사이트에 자체 분석 도구를 넣지 않았습니다

# 보관 기간과 삭제 방법
- 휴대폰: 직접 삭제할 때까지 보관됩니다. ‘설정 → 백업 및 데이터 관리 → 기기 데이터 삭제’를 이용하거나 앱을 제거하세요.
- 클라우드: 삭제를 요청할 때까지 보관됩니다. 로그아웃해도 클라우드 데이터는 삭제되지 않습니다. [계정 및 데이터 삭제](@delete) 절차에 따라 요청하면 30일 이내에 완료합니다.
- 문의 이메일: 문제가 해결된 뒤 삭제를 요청할 수 있습니다.

# 데이터를 처리하는 업체
- Google Firebase: 로그인과 클라우드 저장. [개인정보 안내]({F})
- Google AdMob: 광고. [개인정보처리방침]({G})
- GitHub Pages: 이 웹사이트를 호스팅하며 방문자의 IP 주소를 기록할 수 있습니다. [개인정보 보호정책]({H})

이 서비스들은 거주 국가 밖에서 데이터를 처리할 수 있습니다. 전송은 HTTPS로 암호화하지만 완벽하게 안전한 방법은 없습니다.

# 이용자의 권리
데이터 열람, 정정, 내보내기, 삭제를 요청하고 동의를 철회할 수 있습니다. 거주 지역의 법에 따라 개인정보 감독기관에 민원을 제기하는 등 다른 권리가 있을 수 있습니다. 이메일로 연락 주세요. 게임 이용에는 영향이 없습니다.

유럽경제지역(EEA), 영국, 스위스의 처리 근거: 클라우드 저장은 이용자의 요청에 따라 제공하는 서비스이며, 건강과 관련될 수 있는 기록은 동의에 따라 처리합니다. 광고는 동의에 근거합니다.

# 아동
이 게임은 만 18세 이상의 직장인을 위한 것입니다. 어린이나 청소년을 대상으로 하지 않으며, 만 18세 미만인 사람의 데이터를 고의로 수집하지 않습니다. 자녀가 데이터를 제공한 사실을 알게 된 보호자께서는 연락해 주시면 삭제하겠습니다.

# 이 웹사이트
이 웹사이트는 쿠키를 사용하지 않으며 광고도 없습니다. 첫 화면 영수증의 금액은 브라우저 안에서만 계산되고 어디에도 전송되지 않습니다.

# 방침 변경
내용이 바뀌면 이 페이지와 날짜를 갱신합니다. 중요한 변경은 앱에서도 알립니다.

# 문의
Poop Thief 개발자: [{MAIL}](mailto:{MAIL})'''}

TERMS={
'zh':f'''下載或使用「便便小偷」，表示你同意這些條款。若不同意，請不要使用。

# 這是娛樂用的遊戲
App 依你自己填的薪資和計時結果換算金額，結果只供娛樂，不是薪資單、工時紀錄、會計或法律文件，也不代表你真的多領了錢。

如廁時間和次數都不需要刻意增加，獎勵也不是健康建議。身體不舒服時，請找醫師。

# 偷薪幣
偷薪幣是遊戲內的獎勵，不能換成現金、禮券或商品，不能轉讓，也沒有金錢價值。看廣告完全自願，提早關閉就不會得到獎勵。

# 你的責任
- 遵守你的公司規定和當地法律
- 保管好自己的手機、Google 帳號和備份檔
- 不破解、不干擾 App 或雲端服務，不用不正當的方式取得獎勵

# 存檔
請定期備份。刪除 App、清除資料、覆蓋存檔或裝置故障，都可能使沒有備份的進度消失。

# 我們的權利
遊戲的角色、美術、音樂、文字和程式，由開發者或授權人擁有。你可以分享遊戲產生的戰績圖片，但不能把素材拿去販售或做成其他產品。

# 服務變動
我們可能更新、調整或停止部分功能。如果雲端存檔要停止服務，會盡可能提前在 App 內通知，讓你有時間匯出備份。

# 責任範圍
App 依現況提供。在法律允許的範圍內，我們不保證它完全不出錯，也不對因使用 App 造成的間接損失負責。這些條款不限制你所在地法律保障的消費者權利。

# 隱私與聯絡
資料的處理方式請看[隱私權政策](@privacy)。有問題請來信 [{MAIL}](mailto:{MAIL})。''',
'en':f'''By downloading or using Poop Thief, you agree to these terms. If you do not agree, please do not use it.

# This is a game for fun
The app converts time into money using the pay you enter. The result is entertainment. It is not a payslip, time sheet, accounting document or legal document, and it does not mean you were actually paid anything extra.

There is no need to go more often or stay longer, and rewards are not health advice. If you feel unwell, see a doctor.

# Coins
Coins are in-game rewards. They cannot be exchanged for cash, vouchers or goods, cannot be transferred, and have no monetary value. Watching ads is entirely optional. Closing an ad early gives no reward.

# Your responsibilities
- Follow your workplace rules and local law
- Look after your phone, Google account and backup files
- Do not hack or disrupt the app or cloud service, or obtain rewards by unfair means

# Saves
Please back up regularly. Removing the app, clearing data, overwriting a save or a device failure can erase progress that was not backed up.

# Our rights
The characters, art, music, text and code belong to the developer or its licensors. You may share the result images the game creates, but you may not sell the game’s assets or use them in other products.

# Changes to the service
We may update, adjust or end some features. If cloud save is going to end, we will try to announce it in the app ahead of time so you can export a backup.

# Liability
The app is provided as is. As far as the law allows, we do not promise it is free of errors, and we are not responsible for indirect loss from using it. These terms do not limit consumer rights protected by the law where you live.

# Privacy and contact
See the [privacy policy](@privacy) for how data is handled. Questions? Email [{MAIL}](mailto:{MAIL}).''',
'fr':f'''En téléchargeant ou en utilisant Poop Thief, vous acceptez ces conditions. Dans le cas contraire, merci de ne pas l’utiliser.

# Un jeu pour s’amuser
L’application convertit du temps en argent à partir du salaire que vous saisissez. Le résultat est un divertissement. Ce n’est ni une fiche de paie, ni un relevé d’heures, ni un document comptable ou juridique, et vous n’avez rien gagné de plus.

Inutile d’aller aux toilettes plus souvent ou d’y rester plus longtemps : les récompenses ne sont pas des conseils de santé. Si vous ne vous sentez pas bien, consultez un médecin.

# Pièces
Les pièces sont des récompenses du jeu. Elles ne sont ni échangeables contre de l’argent, des bons ou des biens, ni transférables, et n’ont aucune valeur monétaire. Regarder une pub est facultatif. La fermer avant la fin ne donne pas de récompense.

# Vos responsabilités
- Respecter les règles de votre employeur et la loi locale
- Protéger votre téléphone, votre compte Google et vos sauvegardes
- Ne pas pirater ni perturber l’application ou le service cloud, ni obtenir des récompenses de façon déloyale

# Sauvegardes
Sauvegardez régulièrement. La suppression de l’application, l’effacement des données, l’écrasement d’une sauvegarde ou une panne de l’appareil peuvent faire disparaître la progression non sauvegardée.

# Nos droits
Les personnages, dessins, musiques, textes et le code appartiennent au développeur ou à ses concédants. Vous pouvez partager les images de résultat créées par le jeu, mais pas vendre les éléments du jeu ni les utiliser dans d’autres produits.

# Évolution du service
Nous pouvons modifier ou arrêter certaines fonctions. Si la sauvegarde cloud doit s’arrêter, nous essaierons de l’annoncer à l’avance dans l’application pour vous laisser exporter une sauvegarde.

# Responsabilité
L’application est fournie en l’état. Dans les limites permises par la loi, nous ne garantissons pas l’absence d’erreurs et ne répondons pas des pertes indirectes liées à son utilisation. Ces conditions ne limitent pas les droits des consommateurs garantis par la loi de votre lieu de résidence.

# Confidentialité et contact
Le traitement des données est décrit dans la [politique de confidentialité](@privacy). Une question ? Écrivez à [{MAIL}](mailto:{MAIL}).''',
'ja':f'''Poop Thief をダウンロードまたは使用すると、この規約に同意したことになります。同意しない場合は使用しないでください。

# 娯楽のためのゲームです
アプリは、入力した給料をもとに時間を金額へ換算します。結果は娯楽用です。給与明細、勤怠記録、会計書類、法的書類ではなく、実際に収入が増えたことを示すものでもありません。

トイレの回数や時間を増やす必要はなく、報酬は健康に関する助言ではありません。体調が悪いときは医師に相談してください。

# コイン
コインはゲーム内の報酬です。現金、金券、商品との交換や譲渡はできず、金銭的な価値はありません。広告の視聴は任意です。途中で閉じると報酬は受け取れません。

# 利用者の責任
- 勤務先の規則とお住まいの地域の法律を守る
- 端末、Google アカウント、バックアップファイルを自分で管理する
- アプリやクラウドの改ざん、妨害、不正な方法での報酬の取得をしない

# セーブデータ
定期的にバックアップしてください。アプリの削除、データの消去、セーブの上書き、端末の故障により、バックアップのない進行状況が失われることがあります。

# 権利について
キャラクター、イラスト、音楽、文章、プログラムは、開発者または権利者に帰属します。ゲームが作成した結果画像は共有できますが、素材の販売や他の製品への利用はできません。

# サービスの変更
機能を更新、変更、終了することがあります。クラウドセーブを終了する場合は、バックアップを書き出せるよう、できる限り事前にアプリ内でお知らせします。

# 責任の範囲
アプリは現状のまま提供します。法律で認められる範囲で、誤りがないことを保証せず、使用による間接的な損失について責任を負いません。この規約は、お住まいの地域の法律で保護される消費者の権利を制限しません。

# プライバシーとお問い合わせ
データの取り扱いは[プライバシーポリシー](@privacy)をご覧ください。お問い合わせは [{MAIL}](mailto:{MAIL}) まで。''',
'ko':f'''Poop Thief를 다운로드하거나 사용하면 이 약관에 동의하는 것으로 봅니다. 동의하지 않으면 사용하지 마세요.

# 재미를 위한 게임입니다
앱은 입력한 급여를 기준으로 시간을 금액으로 환산합니다. 결과는 오락용이며 급여 명세서, 근무 시간 기록, 회계 또는 법률 문서가 아닙니다. 실제로 돈을 더 받았다는 뜻도 아닙니다.

화장실에 더 자주 가거나 더 오래 있을 필요는 없으며, 보상은 건강 조언이 아닙니다. 몸이 좋지 않으면 의사와 상담하세요.

# 코인
코인은 게임 안의 보상입니다. 현금, 상품권, 상품으로 바꾸거나 양도할 수 없으며 금전적 가치가 없습니다. 광고 시청은 전적으로 선택 사항이며, 중간에 닫으면 보상을 받을 수 없습니다.

# 이용자의 책임
- 직장 규정과 현지 법을 지킵니다
- 휴대폰, Google 계정, 백업 파일을 직접 관리합니다
- 앱이나 클라우드 서비스를 해킹·변조하거나 방해하지 않고, 부정한 방법으로 보상을 얻지 않습니다

# 저장 데이터
정기적으로 백업하세요. 앱 삭제, 데이터 삭제, 저장 덮어쓰기, 기기 고장으로 백업하지 않은 진행 상황이 사라질 수 있습니다.

# 권리
캐릭터, 그림, 음악, 글, 프로그램은 개발자 또는 권리자의 소유입니다. 게임이 만든 결과 이미지는 공유할 수 있지만, 게임 소재를 판매하거나 다른 제품에 사용할 수 없습니다.

# 서비스 변경
일부 기능을 업데이트, 조정 또는 종료할 수 있습니다. 클라우드 저장을 종료할 경우, 백업을 내보낼 수 있도록 가능한 한 미리 앱에서 알리겠습니다.

# 책임 범위
앱은 있는 그대로 제공됩니다. 법이 허용하는 범위에서 오류가 없음을 보장하지 않으며, 앱 사용으로 인한 간접손해에 대해 책임을 지지 않습니다. 이 약관은 거주 지역의 법이 보호하는 소비자 권리를 제한하지 않습니다.

# 개인정보와 문의
데이터 처리 방식은 [개인정보처리방침](@privacy)을 참고하세요. 문의는 [{MAIL}](mailto:{MAIL})로 보내 주세요.'''}

# {REQ} becomes the button that opens a prepared email.
DELETE={
'zh':f'''這裡說明如何刪除「便便小偷」的雲端帳號與存檔。只在手機上玩、從未用 Google 登入的話，雲端沒有你的資料，直接看下方「只刪除手機上的資料」。

# 刪除雲端帳號和存檔
1. 想保留紀錄的話，先在「設定 → 備份與資料管理」匯出備份。
2. 在每一台登入過的裝置，打開「設定 → Google 雲端存檔」，按「登出並清除此機進度」。沒有登出的裝置會再次上傳存檔。
3. 用你登入遊戲的 Google 帳號寄信給我們，主旨寫「刪除便便小偷帳號」。
{{REQ}}
信裡不需要寫薪資、紀錄或密碼，我們也不會向你要密碼。

確認信件來自該帳號後，我們會在 30 天內刪除，並回信通知。刪除後無法復原。

# 會刪除什麼
- 雲端存檔：薪資、如廁紀錄、暱稱、任務、偷薪幣、造型和設定
- 登入資料：電子郵件、姓名、大頭照網址和帳號識別碼

只想刪除雲端存檔、保留登入資料也可以，請在信裡註明。

# 不會刪除什麼
- 你自己匯出的備份檔和已分享的圖片
- 你的 Google 帳號本身
- Google AdMob 自行保存的廣告資料，請在 Google 帳號和 Android 設定中管理

我們收到的申請信會保留到處理完成，之後可以要求刪除。

# 只刪除手機上的資料
打開「設定 → 備份與資料管理 → 清除本機資料」，或解除安裝 App。不需要聯絡我們。''',
'en':f'''This page explains how to delete your Poop Thief (便便小偷) cloud account and save. If you only play on your phone and never signed in with Google, there is nothing of yours in the cloud. Go straight to “Delete data on your phone only”.

# Delete your cloud account and save
1. If you want to keep your records, export a backup first in Settings → Backups & data.
2. On every device you signed in on, open Settings → Google cloud save and tap “Sign out and clear this device”. A device that stays signed in will upload the save again.
3. Email us from the Google account you use in the game, with the subject “Delete my Poop Thief account”.
{{REQ}}
Do not include your pay, records or password. We will never ask for your password.

Once we confirm the email comes from that account, we delete the data within 30 days and reply to let you know. This cannot be undone.

# What we delete
- Cloud save: pay, bathroom records, nickname, tasks, coins, outfits and settings
- Sign-in data: email, name, profile picture URL and account identifier

You can also ask us to delete only the cloud save and keep the sign-in data. Just say so in the email.

# What we do not delete
- Backup files you exported and images you shared
- Your Google account itself
- Ad data kept by Google AdMob. Manage it in your Google account and Android settings

We keep your request email until it is handled. After that you can ask us to delete it too.

# Delete data on your phone only
Open Settings → Backups & data → Clear local data, or uninstall the app. You do not need to contact us.''',
'fr':f'''Cette page explique comment supprimer votre compte cloud et votre sauvegarde Poop Thief (便便小偷). Si vous jouez uniquement sur votre téléphone sans connexion Google, le cloud ne contient rien de vous. Passez à « Supprimer seulement les données du téléphone ».

# Supprimer le compte cloud et la sauvegarde
1. Pour garder votre historique, exportez d’abord une sauvegarde dans Réglages → Sauvegardes et données.
2. Sur chaque appareil connecté, ouvrez Réglages → Sauvegarde Google et touchez « Déconnexion et effacement local ». Un appareil resté connecté renverrait la sauvegarde.
3. Écrivez-nous depuis le compte Google utilisé dans le jeu, avec l’objet « Supprimer mon compte Poop Thief ».
{{REQ}}
N’indiquez ni salaire, ni historique, ni mot de passe. Nous ne vous demanderons jamais votre mot de passe.

Après avoir vérifié que l’e-mail vient bien de ce compte, nous supprimons les données sous 30 jours et vous répondons. C’est irréversible.

# Ce que nous supprimons
- La sauvegarde cloud : salaire, passages aux toilettes, pseudo, défis, pièces, tenues et réglages
- Les données de connexion : e-mail, nom, URL de la photo de profil et identifiant du compte

Vous pouvez aussi demander la suppression de la seule sauvegarde cloud. Précisez-le dans l’e-mail.

# Ce que nous ne supprimons pas
- Les sauvegardes que vous avez exportées et les images partagées
- Votre compte Google lui-même
- Les données publicitaires conservées par Google AdMob, à gérer dans votre compte Google et les paramètres Android

Nous gardons votre demande jusqu’à son traitement. Vous pouvez ensuite demander sa suppression.

# Supprimer seulement les données du téléphone
Ouvrez Réglages → Sauvegardes et données → Effacer les données locales, ou désinstallez l’application. Inutile de nous contacter.''',
'ja':f'''Poop Thief（便便小偷）のクラウドアカウントとセーブデータを削除する方法です。Google でログインしたことがなければ、クラウドにあなたのデータはありません。「端末内のデータだけを削除する」をご覧ください。

# クラウドアカウントとセーブデータを削除する
1. 記録を残したい場合は、先に「設定 → バックアップとデータ管理」でバックアップを書き出します。
2. ログインしたすべての端末で「設定 → Google クラウドセーブ」を開き、「ログアウトして端末のデータを消去」を押します。ログインしたままの端末があると、セーブが再び送信されます。
3. ゲームで使用している Google アカウントから、件名を「Poop Thief アカウント削除」としてメールを送ってください。
{{REQ}}
給料、記録、パスワードは書かないでください。パスワードをお聞きすることはありません。

そのアカウントからのメールであることを確認し、30 日以内に削除して返信します。削除後は元に戻せません。

# 削除されるもの
- クラウドのセーブデータ：給料、トイレの記録、ニックネーム、ミッション、コイン、衣装、設定
- ログイン情報：メールアドレス、名前、プロフィール画像の URL、アカウント識別子

セーブデータだけの削除もできます。メールにその旨をお書きください。

# 削除されないもの
- ご自身で書き出したバックアップファイルと共有した画像
- Google アカウント自体
- Google AdMob が保存する広告データ。Google アカウントと Android の設定で管理してください

依頼メールは対応が終わるまで保管します。その後、削除を依頼できます。

# 端末内のデータだけを削除する
「設定 → バックアップとデータ管理 → 端末のデータを消去」を開くか、アプリをアンインストールしてください。ご連絡は不要です。''',
'ko':f'''Poop Thief(便便小偷)의 클라우드 계정과 저장 데이터를 삭제하는 방법입니다. Google로 로그인한 적이 없다면 클라우드에 저장된 데이터가 없습니다. ‘휴대폰 데이터만 삭제하기’를 확인하세요.

# 클라우드 계정과 저장 데이터 삭제하기
1. 기록을 남기고 싶다면 먼저 ‘설정 → 백업 및 데이터 관리’에서 백업을 내보내세요.
2. 로그인한 모든 기기에서 ‘설정 → Google 클라우드 저장’을 열고 ‘로그아웃 및 기기 데이터 삭제’를 누르세요. 로그인된 기기가 남아 있으면 데이터가 다시 업로드됩니다.
3. 게임에서 사용하는 Google 계정으로, 제목을 ‘Poop Thief 계정 삭제’로 하여 이메일을 보내 주세요.
{{REQ}}
급여, 기록, 비밀번호는 적지 마세요. 비밀번호를 묻는 일은 없습니다.

해당 계정에서 보낸 메일임을 확인한 뒤 30일 이내에 삭제하고 답장을 드립니다. 삭제한 데이터는 복구할 수 없습니다.

# 삭제되는 항목
- 클라우드 저장 데이터: 급여, 화장실 기록, 닉네임, 미션, 코인, 의상, 설정
- 로그인 정보: 이메일, 이름, 프로필 사진 주소, 계정 식별자

클라우드 저장 데이터만 삭제할 수도 있습니다. 이메일에 적어 주세요.

# 삭제되지 않는 항목
- 직접 내보낸 백업 파일과 공유한 이미지
- Google 계정 자체
- Google AdMob이 보관하는 광고 데이터. Google 계정과 Android 설정에서 관리하세요

요청 메일은 처리가 끝날 때까지 보관하며, 이후 삭제를 요청할 수 있습니다.

# 휴대폰 데이터만 삭제하기
‘설정 → 백업 및 데이터 관리 → 기기 데이터 삭제’를 열거나 앱을 제거하세요. 따로 연락하지 않아도 됩니다.'''}

SUPPORT={
'zh':f'''有問題、建議，或想回報錯誤，直接寄信給我們。
{{MAIL}}
# 回報問題時，附上這些會更快
- 手機型號和 Android 版本
- App 版本
- 做了哪些步驟、看到什麼畫面

截圖前請先遮住薪資、紀錄和電子郵件。不要寄備份檔或密碼。

# 常見問題
## 換手機怎麼保留進度？
在舊手機的「設定 → 備份與資料管理」匯出備份，再到新手機還原。也可以用 Google 雲端存檔。
## 忘記停止計時怎麼辦？
結算後按「修正時間」，或到紀錄頁編輯那一筆。
## 看完廣告沒有拿到偷薪幣？
廣告出現獲得獎勵的提示才算完成。每種廣告獎勵都有每日次數上限，按鈕下方會顯示。確實看完卻沒入帳，請來信告訴我們大約的時間。
## 怎麼刪除帳號？
請看[刪除帳號與資料](@delete)。''',
'en':f'''Questions, ideas or a bug to report? Email us.
{{MAIL}}
# What helps us fix a problem
- Phone model and Android version
- App version
- The steps you took and what you saw

Hide or blur your pay, records and email address in a screenshot before you send it. Do not send backup files or passwords.

# Common questions
## How do I keep my progress on a new phone?
Export a backup on the old phone in Settings → Backups & data, then restore it on the new one. You can also use Google cloud save.
## I forgot to stop the timer. What now?
Tap “Adjust time” on the receipt, or edit the entry in History.
## I watched an ad but got no coins
The ad must show that the reward was earned. Each ad offer has a daily limit, shown below its button. If you finished it and got nothing, email us the approximate time.
## How do I delete my account?
See [Delete account and data](@delete).''',
'fr':f'''Une question, une idée ou un bug à signaler ? Écrivez-nous.
{{MAIL}}
# Pour nous aider à résoudre un problème
- Modèle du téléphone et version d’Android
- Version de l’application
- Les étapes suivies et ce que vous avez vu

Masquez votre salaire, votre historique et votre e-mail avant d’envoyer une capture. N’envoyez ni sauvegarde ni mot de passe.

# Questions fréquentes
## Comment garder ma progression sur un nouveau téléphone ?
Exportez une sauvegarde dans Réglages → Sauvegardes et données sur l’ancien téléphone, puis restaurez-la sur le nouveau. La sauvegarde Google fonctionne aussi.
## J’ai oublié d’arrêter le chrono
Touchez « Corriger la durée » sur le ticket, ou modifiez l’entrée dans le Journal.
## J’ai regardé une pub sans recevoir de pièces
La pub doit indiquer que la récompense est obtenue. Chaque offre a une limite quotidienne, indiquée sous son bouton. Si vous l’avez terminée sans rien recevoir, écrivez-nous l’heure approximative.
## Comment supprimer mon compte ?
Voir [Supprimer le compte et les données](@delete).''',
'ja':f'''ご質問、ご提案、不具合の報告は、メールでお送りください。
{{MAIL}}
# 不具合の報告に含めていただきたいこと
- 端末の機種名と Android のバージョン
- アプリのバージョン
- 行った操作と表示された画面

スクリーンショットを送る前に、給料、記録、メールアドレスを隠してください。バックアップファイルやパスワードは送らないでください。

# よくある質問
## 機種変更で進行状況を引き継ぐには？
古い端末の「設定 → バックアップとデータ管理」でバックアップを書き出し、新しい端末で復元します。Google クラウドセーブも使えます。
## タイマーを止め忘れました
レシートの「時間を修正」を押すか、記録画面でその記録を編集してください。
## 広告を見たのにコインが届きません
広告に報酬獲得の表示が出ると完了です。広告報酬の種類ごとに 1 日の回数上限があり、ボタンの下に表示されます。最後まで見ても届かない場合は、おおよその時刻をメールでお知らせください。
## アカウントを削除するには？
[アカウントとデータの削除](@delete)をご覧ください。''',
'ko':f'''질문, 제안, 오류 신고는 이메일로 보내 주세요.
{{MAIL}}
# 문제를 신고할 때 알려 주세요
- 휴대폰 기종과 Android 버전
- 앱 버전
- 진행한 순서와 표시된 화면

스크린샷을 보내기 전에 급여, 기록, 이메일 주소를 가려 주세요. 백업 파일이나 비밀번호는 보내지 마세요.

# 자주 묻는 질문
## 새 휴대폰에서 진행 상황을 이어가려면?
기존 휴대폰의 ‘설정 → 백업 및 데이터 관리’에서 백업을 내보낸 뒤 새 휴대폰에서 복원하세요. Google 클라우드 저장도 사용할 수 있습니다.
## 타이머 끄는 것을 잊었어요
영수증에서 ‘시간 수정’을 누르거나 기록 화면에서 해당 기록을 편집하세요.
## 광고를 봤는데 코인이 들어오지 않았어요
광고에 보상 지급 표시가 나와야 완료됩니다. 광고 보상 종류마다 하루 횟수 한도가 있으며 버튼 아래에 표시됩니다. 끝까지 봤는데도 받지 못했다면 대략적인 시각을 이메일로 알려 주세요.
## 계정을 삭제하려면?
[계정 및 데이터 삭제](@delete)를 확인하세요.'''}
