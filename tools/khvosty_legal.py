"""Legal texts of Khvosty: one source for the app (tools/gen_legal.py) and for blumixy.store (tools/build.py there).

If you change a text, change DATE, run tools/gen_legal.py here and copy this file to the site repository.
"""
from datetime import date

DATE = date(2026, 12, 29)
EMAIL = "support@blumixy.store"
SITE = "https://blumixy.store"

LEGAL = {
    "khvosty-privacy": {
        "en": ("Khvosty privacy policy", "What data the Khvosty app for pet owners collects, why, who sees it and how to delete it.", [
            ("Who we are", [
                f"Khvosty (“Хвости”) is an Android app made by blumixy where pet owners meet through their pets. Questions about your data and requests to delete it: {EMAIL}.",
            ]),
            ("What we collect", [
                "Account: your email address and sign-in ID (email or Google).",
                "Owner profile: your name and, if you choose, a photo, a description and dog-walker details (bio, price).",
                "Pets: name, species, breed, size, age, personality, description, photo.",
                "What you publish or send: posts, stories, forum topics, replies and ads, likes, follows, chat messages and photos, group walks, dog-walking bookings, reports and reviews, lost-pet alerts, places on the map.",
                "Private notes only you can see: health reminders, the pet’s medical card and walks recorded with your tracker.",
                "Approximate location: to show people and events nearby we store your position rounded to a few hundred metres.",
                "Exact location: a lost-pet alert, a group walk and a place you add are saved where you put them. During a booked walk, see below.",
                "Safety data: reports you send, whom you blocked, and the date you accepted the Terms of use.",
                "Technical data: your phone’s notification token and language; if the app crashes, the device model, Android and app version and error details.",
            ]),
            ("Location during a booked walk", [
                "If you are the walker and press “Start the walk”, the pet’s owner sees your exact route until you press “Finish the walk”. Recording continues while the app is closed or not in use, and a permanent notification reminds you of this.",
                "When the walk ends, the route is deleted. Only the time and distance stay in the report.",
            ]),
            ("Why we use it", [
                "To run the app: profiles, feed, stories, Nearby, chats, walks, dog walking, alerts and notifications.",
                "To keep people safe: review reports, remove content that breaks the rules and block offenders.",
                "To find and fix errors.",
                "We don’t sell your data and don’t use it for advertising.",
            ]),
            ("Who can see it", [
                "Other signed-in users see your profile, pets, posts, stories, walks, alerts and an approximate distance to you. You can hide from Nearby in Settings → “Show me on the map”.",
                "Forum topics, replies and ads are visible to all signed-in users. If you post anonymously, other users don’t see your name or profile, but we store who wrote it, and moderators can see it. Which topics you follow or save is visible only to you.",
                "Messages are visible only to the people in the chat. If someone reports a message, its text is sent to our moderator.",
                "Bookings are visible only to the owner and the walker. Reviews of walkers are visible to everyone.",
                "Reports are visible only to moderators. The reported person isn’t told who sent the report.",
            ]),
            ("Who processes it", [
                "Google Firebase stores accounts and the database (servers in the European Union), delivers notifications and collects crash reports. Google’s policy: https://policies.google.com/privacy",
                "Photos and notifications go through our rented server (Contabo, European Union) over an encrypted Cloudflare connection. Metadata, including where a photo was taken, is removed from photos before they are saved.",
                "Maps are loaded from OpenStreetMap: its servers receive your network address and the area of the map you look at.",
            ]),
            ("How long we keep it", [
                "Your data is kept while your account exists.",
                "Stories disappear after 24 hours, then the record and the photo are deleted from the server. A reported story is kept until the report is reviewed.",
                "Flea market ads leave the list after 30 days unless you extend them, and are deleted 60 days after that.",
                "Reviewed reports are deleted after 90 days. Crash reports are kept for up to 90 days.",
                "Every day we make a backup and keep it on our server and in our private Google Drive. Deleted data disappears from backups within 30 days.",
            ]),
            ("Deleting your account", [
                "In the app: Profile → Settings → Delete account. Your profile, pets, posts, forum topics (with the replies in them), your replies, stories, photos, alerts, walks, reminders, medical cards and sign-in are deleted.",
                "Messages you sent stay in the other person’s chat, and reviews and walk reports stay in the other person’s booking, without your profile. Email us if you want them deleted too.",
                f"Without the app: see “Delete your Khvosty account” on {SITE}/khvosty/delete-account.html or write to {EMAIL}.",
            ]),
            ("Your rights", [
                "You can see and correct your data in the app, delete it, or ask us by email for a copy, a correction, a restriction or deletion. If you live in the European Union, you can also complain to your data protection authority.",
            ]),
            ("Age", [
                "Khvosty is for people aged 18 and over. If we learn that an account belongs to a child, we delete it.",
            ]),
            ("Changes", [
                "If this policy changes, we’ll update this page, the text in the app and the date above.",
            ]),
        ]),
        "uk": ("Політика конфіденційності «Хвостів»", "Які дані збирає застосунок для власників тварин «Хвости», навіщо, хто їх бачить і як їх видалити.", [
            ("Хто ми", [
                f"«Хвости» (Khvosty) — застосунок для Android від blumixy, у якому власники тварин знайомляться через своїх улюбленців. Питання щодо даних і запити на видалення: {EMAIL}.",
            ]),
            ("Що ми збираємо", [
                "Акаунт: адреса пошти та ідентифікатор входу (пошта або Google).",
                "Профіль власника: ім’я, а за бажанням фото, опис і дані вигульника (опис, ціна).",
                "Улюбленці: ім’я, вид, порода, розмір, вік, характер, опис, фото.",
                "Те, що ви публікуєте чи надсилаєте: пости, історії, теми, відповіді й оголошення на форумі, лайки, підписки, повідомлення й фото в чатах, спільні прогулянки, заявки на вигул, звіти й відгуки, тривоги про загублених тварин, місця на мапі.",
                "Особисті записи, які бачите лише ви: нагадування про здоров’я, медична картка улюбленця і прогулянки, записані вашим трекером.",
                "Приблизне місцезнаходження: щоб показати людей і події поруч, ми зберігаємо вашу позицію, округлену до кількох сотень метрів.",
                "Точне місцезнаходження: тривога про загублену тварину, спільна прогулянка і додане місце зберігаються там, де ви їх поставили. Про замовлений вигул — нижче.",
                "Дані для безпеки: надіслані вами скарги, кого ви заблокували і коли прийняли Умови користування.",
                "Технічні дані: ідентифікатор телефона для сповіщень і мова; якщо застосунок аварійно закрився — модель телефона, версія Android і застосунку та опис помилки.",
            ]),
            ("Місцезнаходження під час вигулу", [
                "Якщо ви вигульник і натиснули «Почати прогулянку», власник тварини бачить ваш точний маршрут, доки ви не натиснете «Завершити прогулянку». Запис триває, навіть коли застосунок згорнуто або ви ним не користуєтеся; про це нагадує постійне сповіщення.",
                "Після завершення маршрут видаляється. У звіті лишаються тільки час і відстань.",
            ]),
            ("Навіщо ми це використовуємо", [
                "Щоб застосунок працював: профілі, стрічка, історії, «Поруч», чати, прогулянки, вигул, тривоги й сповіщення.",
                "Щоб захищати людей: розглядати скарги, видаляти вміст, який порушує правила, і блокувати порушників.",
                "Щоб знаходити й виправляти помилки.",
                "Ми не продаємо ваші дані й не використовуємо їх для реклами.",
            ]),
            ("Хто бачить дані", [
                "Інші користувачі бачать ваш профіль, улюбленців, пости, історії, прогулянки, тривоги й приблизну відстань до вас. Сховатися з «Поруч» можна в налаштуваннях: «Показувати мене на мапі».",
                "Теми, відповіді й оголошення на форумі бачать усі користувачі. Якщо ви пишете анонімно, інші не бачать вашого імені й профілю, але ми зберігаємо, хто автор, і його бачать модератори. За якими темами ви стежите і що зберегли, бачите лише ви.",
                "Повідомлення бачать лише учасники чату. Якщо хтось поскаржиться на повідомлення, його текст отримає наш модератор.",
                "Заявки на вигул бачать лише власник і вигульник. Відгуки про вигульників бачать усі.",
                "Скарги бачать лише модератори. Людина, на яку поскаржилися, не дізнається, хто це зробив.",
            ]),
            ("Хто обробляє дані", [
                "Google Firebase зберігає акаунти й базу даних (сервери в Європейському Союзі), доставляє сповіщення і збирає звіти про збої. Політика Google: https://policies.google.com/privacy",
                "Фото і сповіщення проходять через наш орендований сервер (Contabo, Європейський Союз) зашифрованим з’єднанням Cloudflare. Перед збереженням із фото видаляються метадані, зокрема місце зйомки.",
                "Мапи завантажуються з OpenStreetMap: його сервери отримують вашу мережеву адресу і ділянку мапи, яку ви переглядаєте.",
            ]),
            ("Скільки зберігаємо", [
                "Дані зберігаються, поки існує ваш акаунт.",
                "Історії зникають через 24 години, після чого запис і фото видаляються із сервера. Історія, на яку поскаржилися, зберігається до розгляду скарги.",
                "Оголошення барахолки зникають зі списку через 30 днів, якщо їх не продовжити, а ще через 60 днів видаляються.",
                "Розглянуті скарги видаляються через 90 днів. Звіти про збої зберігаються до 90 днів.",
                "Щодня ми робимо резервну копію й зберігаємо її на нашому сервері та в нашому закритому Google Диску. Видалені дані зникають із копій протягом 30 днів.",
            ]),
            ("Видалення акаунта", [
                "У застосунку: Профіль → Налаштування → Видалити акаунт. Видаляються профіль, улюбленці, пости, теми форуму (разом із відповідями в них), ваші відповіді, історії, фото, тривоги, прогулянки, нагадування, медичні картки і вхід.",
                "Надіслані вами повідомлення лишаються в чаті співрозмовника, а відгуки й звіти про вигул — у заявці іншої сторони, без вашого профілю. Напишіть нам, якщо хочете видалити й їх.",
                f"Без застосунку: сторінка «Видалення акаунта „Хвостів“» {SITE}/uk/khvosty/delete-account.html або лист на {EMAIL}.",
            ]),
            ("Ваші права", [
                "Ви можете переглядати й виправляти свої дані в застосунку, видалити їх або попросити листом копію, виправлення, обмеження обробки чи видалення. Якщо ви живете в Європейському Союзі, ви також можете поскаржитися до органу із захисту даних.",
            ]),
            ("Вік", [
                "«Хвости» призначені для людей від 18 років. Якщо ми дізнаємося, що акаунт належить дитині, ми його видалимо.",
            ]),
            ("Зміни", [
                "Якщо політика зміниться, ми оновимо цю сторінку, текст у застосунку і дату вгорі.",
            ]),
        ]),
    },
    "khvosty-terms": {
        "en": ("Khvosty terms of use", "Rules of the Khvosty app: who can use it, what is not allowed and how to stay safe.", [
            ("About these terms", [
                f"Khvosty (“Хвости”) is an Android app made by blumixy. You can use it only if you accept these terms. Questions: {EMAIL}.",
                "You must be at least 18 years old. Use your own account and don’t pretend to be someone else.",
            ]),
            ("What is not allowed", [
                "Cruelty to animals, or content that shows or encourages it, including animal fights.",
                "Insults, threats, bullying, hate or discrimination, and sharing other people’s personal data.",
                "Sexual content, violence, and anything illegal. Any sexual content involving minors or exploitation of children is strictly forbidden: we delete it, block the account and report it to the authorities.",
                "Spam, scams, fake profiles, false lost-pet alerts, invented places or paid reviews.",
                "Selling animals, or offering medicines or prohibited goods in any way.",
                "Trying to break the app, collecting other users’ data or following people.",
            ]),
            ("Reports and moderation", [
                "Tap ⋮ (or hold a message) to report content or a person, or to block someone. We review every report.",
                "We may hide or delete content and limit or block accounts that break these rules. Places, forum topics and replies reported by several people are hidden until checked.",
                f"If you think a decision was wrong, write to {EMAIL} and we’ll look at it again.",
            ]),
            ("Your content", [
                "Your photos and texts stay yours. You allow us to store and show them in the app so that it works. Publish only what you have the right to publish.",
            ]),
            ("Forum", [
                "Write in the section that fits and respect other people. You can post anonymously, except in “Lost and found” and “Flea market”. These terms apply to anonymous posts too, and moderators can see the author.",
                "Advice on the forum comes from other users, not from vets, and doesn’t replace a vet.",
                "During the first 3 days a new account can create up to 3 topics a day and can’t add links.",
            ]),
            ("Flea market", [
                "Private ads for pet goods only: food, collars, toys, beds, carriers, clothes, bowls, cages and similar things. Food must be unopened and within its best-before date.",
                "Not allowed: medicines, including those for fleas and worms; selling animals; products from rare or protected animals; counterfeits and dangerous goods. An animal can only be given away for free or looked for.",
                "Khvosty doesn’t sell these goods, doesn’t take payments and doesn’t deliver. We are not a party to the deal and don’t check the goods or the people. Agree directly, look at the item before paying and don’t pay strangers in advance.",
                "The author is responsible for the ad being truthful and for following the law, including tax rules.",
            ]),
            ("Meetings and dog walking", [
                "We don’t check people’s identity or documents. “Trusted by reviews” only means good reviews from other users. Meet in public places and decide for yourself whom to trust with your pet.",
                "The owner and the walker agree on the walk and payment directly. We are not a party to that agreement and don’t take payments.",
                "The walker is responsible for the pet during the walk and follows local rules on leashes and cleaning up.",
            ]),
            ("Health information", [
                "Reminders and the medical card are only notes. They don’t replace a vet. In an emergency, contact a clinic.",
            ]),
            ("Responsibility", [
                "Data from users, the map and GPS may be inaccurate, and notifications may be late. We provide the app as is and can’t promise it will work without errors.",
                "As far as the law allows, we are not responsible for the actions of users or for losses connected with meetings, dog walking or using the app. This does not limit the rights the law gives you as a consumer.",
            ]),
            ("Ending use", [
                "You can delete your account at any time in Settings. How data is handled is described in the privacy policy.",
            ]),
            ("Changes", [
                "We may update these terms. If the changes are important, the app will ask you to accept them again.",
            ]),
        ]),
        "uk": ("Умови користування «Хвостами»", "Правила застосунку «Хвости»: хто може ним користуватися, що заборонено і як дбати про безпеку.", [
            ("Про ці умови", [
                f"«Хвости» (Khvosty) — застосунок для Android від blumixy. Користуватися ним можна, лише прийнявши ці умови. Питання: {EMAIL}.",
                "Вам має бути щонайменше 18 років. Користуйтеся власним акаунтом і не видавайте себе за іншу людину.",
            ]),
            ("Що заборонено", [
                "Жорстокість до тварин і вміст, який її показує чи заохочує, зокрема бої тварин.",
                "Образи, погрози, цькування, ненависть чи дискримінація, поширення чужих особистих даних.",
                "Сексуальний вміст, насильство і все, що порушує закон. Будь-який сексуальний вміст за участю неповнолітніх або експлуатація дітей суворо заборонені: ми видаляємо такий вміст, блокуємо акаунт і повідомляємо органи влади.",
                "Спам, шахрайство, фейкові профілі, неправдиві тривоги про загублених тварин, вигадані місця й оплачені відгуки.",
                "Продаж тварин, а також пропонування ліків і заборонених товарів у будь-який спосіб.",
                "Спроби зламати застосунок, збирання даних інших користувачів і стеження за людьми.",
            ]),
            ("Скарги й модерація", [
                "Натисніть ⋮ (або утримуйте повідомлення), щоб поскаржитися на вміст чи людину або заблокувати когось. Ми розглядаємо кожну скаргу.",
                "Ми можемо приховати чи видалити вміст і обмежити або заблокувати акаунт, який порушує правила. Місця, теми й відповіді форуму, на які поскаржилися кілька людей, приховуються до перевірки.",
                f"Якщо вважаєте рішення помилковим, напишіть на {EMAIL}, і ми розглянемо його ще раз.",
            ]),
            ("Ваш вміст", [
                "Ваші фото й тексти лишаються вашими. Ви дозволяєте нам зберігати й показувати їх у застосунку, щоб він працював. Публікуйте лише те, на що маєте право.",
            ]),
            ("Форум", [
                "Пишіть у відповідному розділі й поважайте інших. Писати можна анонімно, крім розділів «Загубився / знайшовся» і «Барахолка». Ці умови діють і для анонімних дописів, а модератор бачить автора.",
                "Поради на форумі дають інші користувачі, а не ветеринари. Вони не замінюють ветеринара.",
                "Перші 3 дні новий акаунт може створювати до 3 тем на день і не може додавати посилання.",
            ]),
            ("Барахолка", [
                "Лише приватні оголошення про речі для тварин: корм, нашийники, іграшки, лежаки, переноски, одяг, миски, клітки тощо. Корм має бути в закритій упаковці й з чинним терміном придатності.",
                "Не можна: ліки, зокрема від бліх і глистів; продаж тварин; вироби з рідкісних чи охоронюваних тварин; підробки й небезпечні товари. Тварину можна лише віддати безкоштовно або шукати.",
                "«Хвости» не продають ці товари, не беруть оплату й не доставляють. Ми не є стороною угоди й не перевіряємо товари та людей. Домовляйтеся напряму, оглядайте річ перед оплатою й не платіть наперед незнайомцям.",
                "За правдивість оголошення і дотримання закону, зокрема податкових правил, відповідає його автор.",
            ]),
            ("Зустрічі й вигул", [
                "Ми не перевіряємо особу й документи людей. «Перевірений відгуками» означає лише хороші відгуки інших користувачів. Зустрічайтеся в людних місцях і самі вирішуйте, кому довірити тварину.",
                "Власник і вигульник домовляються про вигул і оплату напряму. Ми не є стороною цієї домовленості й не приймаємо платежів.",
                "Під час прогулянки за тварину відповідає вигульник. Він дотримується місцевих правил щодо повідця й прибирання.",
            ]),
            ("Інформація про здоров’я", [
                "Нагадування й медична картка — лише записи. Вони не замінюють ветеринара. У невідкладному випадку звертайтеся до клініки.",
            ]),
            ("Відповідальність", [
                "Дані від користувачів, мапа й GPS можуть бути неточними, а сповіщення — запізнюватися. Ми надаємо застосунок «як є» і не можемо обіцяти роботу без помилок.",
                "Наскільки це дозволяє закон, ми не відповідаємо за дії користувачів і за збитки, пов’язані із зустрічами, вигулом чи користуванням застосунком. Це не обмежує прав, які закон дає вам як споживачу.",
            ]),
            ("Припинення користування", [
                "Акаунт можна будь-коли видалити в налаштуваннях. Як обробляються дані, описано в політиці конфіденційності.",
            ]),
            ("Зміни", [
                "Ми можемо оновлювати ці умови. Якщо зміни важливі, застосунок попросить прийняти їх знову.",
            ]),
        ]),
    },
    "khvosty-safety": {
        "en": ("Khvosty child safety standards", "How Khvosty prevents child sexual abuse and exploitation and how to report it.", [
            ("Our rule", [
                "Khvosty has zero tolerance for child sexual abuse and exploitation (CSAE), including child sexual abuse material, grooming, sextortion and trafficking. This applies to profiles, posts, stories, messages, photos and any other content.",
                "The app is only for people aged 18 and over.",
            ]),
            ("How to report", [
                "In the app: tap ⋮ next to the content or profile (or hold a message) → Report → “Child safety”. These reports are shown to the moderator first.",
                f"By email: {EMAIL} with the subject “Child safety”. This is also the contact for authorities and for Google Play.",
                "If a child is in danger right now, call the police or your local emergency number first.",
            ]),
            ("What we do", [
                "We remove the content, block the account and report confirmed child sexual abuse material to the relevant authorities, as the law requires.",
                "Please don’t copy or forward such material, even as evidence. A report is enough.",
            ]),
        ]),
        "uk": ("Стандарти безпеки дітей «Хвостів»", "Як «Хвости» запобігають сексуальному насильству над дітьми та їх експлуатації і як про це повідомити.", [
            ("Наше правило", [
                "У «Хвостах» повністю заборонені сексуальне насильство над дітьми та їх експлуатація: матеріали із сексуальним насильством над дітьми, грумінг (втирання в довіру до дитини), шантаж і торгівля людьми. Це стосується профілів, постів, історій, повідомлень, фото й будь-якого іншого вмісту.",
                "Застосунок призначений лише для людей від 18 років.",
            ]),
            ("Як повідомити", [
                "У застосунку: натисніть ⋮ біля вмісту чи профілю (або утримуйте повідомлення) → «Поскаржитися» → «Загроза дитині». Такі скарги модератор бачить першими.",
                f"Поштою: {EMAIL}, тема «Безпека дітей». Це також контакт для органів влади й Google Play.",
                "Якщо дитині загрожує небезпека просто зараз, спершу телефонуйте в поліцію: 102 або 112.",
            ]),
            ("Що ми робимо", [
                "Видаляємо вміст, блокуємо акаунт і повідомляємо відповідні органи про підтверджені матеріали із сексуальним насильством над дітьми, як того вимагає закон.",
                "Будь ласка, не копіюйте й не пересилайте такі матеріали навіть як доказ. Достатньо скарги.",
            ]),
        ]),
    },
    "khvosty-delete": {
        "en": ("Delete your Khvosty account", "How to delete your Khvosty account and data, in the app or by email.", [
            ("In the app (fastest)", [
                "Open Khvosty → Profile → Settings → Delete account → Delete.",
            ]),
            ("Without the app", [
                f"Email {EMAIL} from the address you use to sign in, with the subject “Delete Khvosty account”. We delete the account within 7 days and confirm by email.",
            ]),
            ("What is deleted", [
                "Your sign-in, owner profile, pets, posts, forum topics (with the replies in them), your replies, stories, photos, lost-pet alerts, walks you organised, greetings, blocks, reminders, medical cards, recorded walks, likes and saved places.",
            ]),
            ("What may remain", [
                "Messages in the other person’s chat, and reviews and walk reports in the other person’s booking, without your profile. Ask in the email if you want them deleted too.",
                "Places you added to the map stay without your name, because other people use them.",
                "Reports about breaking the rules: up to 90 days after they are reviewed. Backups: up to 30 days.",
            ]),
        ]),
        "uk": ("Видалення акаунта «Хвостів»", "Як видалити акаунт і дані застосунку «Хвости» — у застосунку або листом.", [
            ("У застосунку (найшвидше)", [
                "Відкрийте «Хвости» → Профіль → Налаштування → Видалити акаунт → Видалити.",
            ]),
            ("Без застосунку", [
                f"Напишіть на {EMAIL} з адреси, якою входите в застосунок, з темою «Видалити акаунт Хвостів». Ми видалимо акаунт протягом 7 днів і підтвердимо листом.",
            ]),
            ("Що видаляється", [
                "Вхід, профіль власника, улюбленці, пости, теми форуму (разом із відповідями в них), ваші відповіді, історії, фото, тривоги про загублених тварин, організовані вами прогулянки, «Привіт», блокування, нагадування, медичні картки, записані прогулянки, лайки і збережені місця.",
            ]),
            ("Що може залишитися", [
                "Повідомлення в чаті співрозмовника, а також відгуки й звіти про вигул у заявці іншої сторони, без вашого профілю. Попросіть у листі, якщо хочете видалити й їх.",
                "Місця, які ви додали на мапу, лишаються без вашого імені, бо ними користуються інші.",
                "Скарги на порушення правил: до 90 днів після розгляду. Резервні копії: до 30 днів.",
            ]),
        ]),
    },
}
