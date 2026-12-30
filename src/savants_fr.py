# Traductions françaises des fatwas audio (Ibn Bāz et Ibn ʿUthaymīn).
# Clé = identifiant de la fatwa sur le site officiel du savant.
# À FAIRE RELIRE par une personne compétente en arabe et en fiqh avant publication.
CATS = [
 ('ihram', 'Iḥrām & mīqāt'),
 ('interdits', 'Interdits de l’iḥrām'),
 ('tawaf', 'Ṭawāf'),
 ('sai', 'Saʿī & taqṣīr'),
 ('femmes', 'Femmes'),
 ('mecque', 'La Mecque'),
 ('medine', 'Médine'),
]
BB = 'bb'   # Ibn Bāz
BO = 'bo'   # Ibn ʿUthaymīn
ITEMS = [
 # ---------- Iḥrām & mīqāt ----------
 (BO, '7d99e916', 'ihram', "Peut-on faire le grand lavage (ghusl) chez soi, puis entrer en iḥrām au mīqāt ?",
  "Oui, il n’y a pas de mal à faire le ghusl chez soi puis à voyager, si ce lavage est fait au moment du départ. Mais s’il peut le faire au mīqāt, c’est mieux."),
 (BB, '6494', 'ihram', "Faut-il entrer en iḥrām après une prière ?",
  "Oui : si c’est une prière obligatoire, elle suffit. Le Prophète ﷺ est entré en iḥrām après la prière du Ẓuhr. S’il n’y a pas de prière obligatoire, il est permis de prier les deux rakʿa des ablutions, puis d’entrer en iḥrām après elles, une fois monté sur sa monture."),
 (BB, '12663', 'ihram', "L’intention (niyya) est-elle obligatoire au moment de l’iḥrām ?",
  "L’intention est indispensable : le Prophète ﷺ a dit « Les actes ne valent que par les intentions. » Il faut donc avoir l’intention de la ʿOmra ou du ḥajj au moment de l’iḥrām, au mīqāt. De même à La Mecque, le 8 (de Dhū al-Ḥijja), en partant pour Minā, il faut avoir l’intention du ḥajj et entrer en iḥrām."),
 (BB, '6493', 'ihram', "Peut-on entrer en iḥrām avant le mīqāt ?",
  "C’est déconseillé (makrūh). Certains pieux prédécesseurs sont entrés en iḥrām depuis le Shām, mais le mieux est de s’en abstenir et de suivre la Sunna : on n’entre en iḥrām qu’au mīqāt."),
 (BO, '15d0659f', 'ihram', "En avion, faut-il entrer en iḥrām un peu avant l’heure annoncée du mīqāt ?",
  "En avion, il faut prendre ses précautions, car l’avion va vite : en un instant, il a déjà dépassé le mīqāt de plusieurs kilomètres. Il convient donc de prendre une marge de deux à cinq minutes, pour ne pas être en faute."),
 # ---------- Interdits ----------
 (BB, '18849', 'interdits', "Peut-on parfumer sa tête pour l’iḥrām ?",
  "Il n’y a pas de mal : le Prophète ﷺ parfumait sa tête et son corps pour son iḥrām. Ce qui est interdit, c’est de parfumer les vêtements. Mettre du parfum sur la tête ou dans la raie des cheveux ne pose pas de problème : ʿĀʾisha a rapporté que le Prophète ﷺ en avait mis dans la raie de ses cheveux au moment de son iḥrām, et qu’elle en voyait encore la trace après.",
  "Précision du site officiel : le Cheikh parle du parfum mis au moment de l’iḥrām, avant de formuler l’intention."),
 (BO, '268744bf', 'interdits', "Peut-on mettre du musc sur ses vêtements d’iḥrām ?",
  "Il n’est pas permis de porter un vêtement d’iḥrām parfumé, ni au musc, ni à l’huile de ʿūd, ni au basilic, ni à la rose, car le Prophète ﷺ a dit : « Ne portez pas de vêtement touché par le safran ou le wars. » Quant à parfumer son corps au moment de l’iḥrām, c’est la Sunna : se parfumer la tête et la barbe, comme cela est établi du Prophète ﷺ."),
 (BB, '17896', 'interdits', "Savon et dentifrice parfumés sont-ils permis en iḥrām ?",
  "Il n’y a pas de mal, car cela ne s’appelle pas du parfum. Utiliser du savon ou du dentifrice n’est pas se parfumer : cela ne nuit donc pas."),
 (BB, '12392', 'interdits', "J’ai couvert ma tête en iḥrām sans savoir que c’était interdit : que dois-je faire ?",
  "Couvrir sa tête par ignorance ou par oubli n’entraîne rien, louange à Allah. Si la personne en iḥrām couvre sa tête, se parfume, coupe ses cheveux ou un ongle par ignorance ou par oubli, elle n’a rien à faire. Il est établi qu’un homme était entré en iḥrām vêtu d’une tunique et couvert de parfum : le Prophète ﷺ lui a ordonné d’ôter la tunique et de laver la trace du parfum, sans lui ordonner de compensation, car il ne savait pas."),
 (BB, '23331', 'interdits', "Qu’en est-il de celui qui coupe ses ongles en état d’iḥrām ?",
  "Un seul ongle : il n’y a rien, c’est pardonné, si Allah le veut. Mais trois ongles ou plus : nourrir six pauvres, ou sacrifier un mouton, ou jeûner trois jours.",
  "Il s’agit de celui qui le fait en connaissance de cause : voir la fiche « par ignorance ou par oubli »."),
 # ---------- Ṭawāf ----------
 (BB, '6685', 'tawaf', "Faut-il une invocation particulière pour chaque tour du ṭawāf ?",
  "Il n’existe pas d’invocation propre à chaque tour ; on trouve cela dans certains livres de rites pour faciliter les choses aux gens. Qu’il s’occupe du dhikr et des invocations. S’il enseigne aux autres, c’est bien, car beaucoup ont besoin qu’on leur apprenne : il n’y a rien de propre au premier ou au deuxième tour. On mentionne Allah et on L’invoque pendant tous les tours, avec ce qui est facile."),
 (BB, '24991', 'tawaf', "Que faire si l’on ne peut pas toucher la Pierre noire ?",
  "On fait un signe vers elle avec la main, ou avec un bâton, en disant « Allāhu akbar », comme l’a fait le Prophète ﷺ."),
 (BB, '15746', 'tawaf', "La prière commence pendant mon ṭawāf : je m’arrête ?",
  "La Sunna est d’interrompre le ṭawāf, quel qu’il soit. Quand on appelle à la prière (iqāma), on s’arrête, on prie, puis on complète le ṭawāf à partir de l’endroit où on l’a interrompu. C’est l’avis juste."),
 (BB, '22522', 'tawaf', "J’ai perdu mes ablutions pendant le ṭawāf : que faire ?",
  "Le ṭawāf est comme la prière : si l’on perd ses ablutions, il est interrompu. On va faire ses ablutions et on le recommence depuis le début, à partir de la Pierre noire ; ce qui a été fait avant ne compte pas. — Même après six tours ? — Même après six tours : on le recommence en entier, comme la prière."),
 (BB, '4697', 'tawaf', "Peut-on passer à l’intérieur du Ḥijr (Ḥijr Ismāʿīl) pendant le ṭawāf ?",
  "Ce tour ne compte pas. Il faut tourner derrière le Ḥijr, car la plus grande partie du Ḥijr fait partie de la Kaʿba. Celui qui passe à l’intérieur doit remplacer ce tour par un autre ; s’il l’a fait deux fois, deux tours, et ainsi de suite jusqu’à compléter."),
 (BB, '13524', 'tawaf', "J’ai oublié les deux rakʿa du ṭawāf et je les ai priées après le saʿī.",
  "Il n’y a pas de mal. Les deux rakʿa du ṭawāf sont une Sunna : même sans elles, le ṭawāf, le ḥajj et la ʿOmra sont valides. Mais c’est une Sunna appuyée qu’il ne faut pas délaisser volontairement : on les prie derrière le Maqām si c’est facile, sinon n’importe où dans la Mosquée sacrée ou dans le Ḥaram. Les prier après le saʿī est valable aussi."),
 (BO, '4a27b904', 'tawaf', "Les deux rakʿa du ṭawāf doivent-elles être priées derrière le Maqām ?",
  "Derrière le Maqām, c’est le mieux. Mais si l’on prie ailleurs, plus loin, parce que c’est plus facile, alors c’est préférable : préserver l’acte d’adoration lui-même passe avant préserver son lieu."),
 # ---------- Saʿī & taqṣīr ----------
 (BB, '24996', 'sai', "Faut-il monter sur les rochers de Ṣafā et Marwa ?",
  "Monter est la Sunna ; l’obligatoire est de parcourir l’espace entre les deux. — Sur le rocher lui-même ? — Là où les gens se tiennent aujourd’hui. — Et s’il ne monte sur rien ? — S’il a parcouru l’espace entre les deux, c’est valable ; monter reste une Sunna."),
 (BB, '1613', 'sai', "Couper seulement quelques cheveux suffit-il pour sortir de la ʿOmra ?",
  "Ce n’est pas ce qu’il faut faire : la coupe doit concerner toute la tête, comme le rasage. On raccourcit l’ensemble de la tête comme on la raserait entièrement. C’est l’avis d’un groupe de savants, et c’est le plus clair selon les preuves."),
 (BB, '14146', 'sai', "J’ai oublié de couper mes cheveux après la ʿOmra : est-elle valide ?",
  "Elle est, semble-t-il, valide. Mais dès que tu t’en souviens, raccourcis ou rase tes cheveux, louange à Allah."),
 # ---------- Femmes ----------
 (BB, '9799', 'femmes', "Que porte la femme en état d’iḥrām ?",
  "En iḥrām, elle se couvre le visage, sans burquʿ (voile cousu au visage), avec son voile habituel, comme elle le fait en public : le voile suffit. Le burquʿ n’est pas permis jusqu’à la fin de l’iḥrām. De même, elle couvre ses mains sans gants : en iḥrām pour la ʿOmra ou le ḥajj, elle ne porte ni gants ni burquʿ, selon la parole du Prophète ﷺ à propos de la femme en iḥrām : « Qu’elle ne porte ni niqāb ni gants. »"),
 (BO, '4e9ea317', 'femmes', "La femme qui a ses règles arrive au mīqāt : que fait-elle ?",
  "Si elle a ses règles en arrivant au mīqāt et qu’elle veut faire la ʿOmra, elle fait le ghusl, entre en iḥrām, et reste ainsi jusqu’à être pure. Une fois pure, elle fait le ṭawāf, le saʿī et se coupe les cheveux. Si elle craint que ses proches repartent avant sa purification, qu’elle n’entre pas en iḥrām ; et s’ils restent finalement jusqu’à ce qu’elle soit pure, elle sort à at-Tanʿīm et y entre en iḥrām."),
 (BB, '16627', 'femmes', "La femme qui a ses règles peut-elle entrer au Ḥaram ?",
  "Passer, oui ; s’y asseoir, non. Traverser la mosquée ou le Ḥaram ne pose pas de problème."),
 (BB, '6682', 'femmes', "Ses règles arrivent après le ṭawāf : peut-elle faire le saʿī ?",
  "Oui, aucun problème : elle fait le saʿī et termine sa ʿOmra ou son ḥajj, car la pureté n’est pas une condition du saʿī. Le Masʿā (lieu du saʿī) est prévu pour les hommes et les femmes, et n’a pas le statut de la mosquée pour ce qui est interdit à la femme qui a ses règles."),
 # ---------- La Mecque ----------
 (BO, '42baf64d', 'mecque', "En entrant à la Mosquée sacrée : deux rakʿa de salutation ou le ṭawāf ?",
  "La Mosquée sacrée est comme les autres mosquées : celui qui y entre pour prier, écouter un rappel ou autre, prie deux rakʿa, selon la parole du Prophète ﷺ : « Lorsque l’un de vous entre à la mosquée, qu’il ne s’assoie pas avant d’avoir prié deux rakʿa. » Mais s’il entre pour faire le ṭawāf, comme celui qui fait la ʿOmra ou un ṭawāf volontaire, le ṭawāf remplace la prière de salutation, car il priera deux rakʿa après le ṭawāf."),
 (BB, '21464', 'mecque', "Après la prière derrière le Maqām, faut-il descendre au puits de Zamzam ?",
  "On fait ce qui est facile, louange à Allah : on boit l’eau qui est à disposition (les fontaines), sans se compliquer. La chose est large."),
 (BO, 'd6086ca6', 'mecque', "Boire de Zamzam après les deux rakʿa fait-il partie de la ʿOmra ?",
  "Je ne l’ai pas mentionné, car le Prophète ﷺ n’a bu de Zamzam (à ce moment-là) que lors du ḥajj."),
 (BB, '12120', 'mecque', "La ʿOmra a-t-elle un ṭawāf d’adieu ?",
  "L’avis juste est qu’elle n’en a pas, car elle se fait toute l’année. Mais faire un ṭawāf d’adieu n’est pas un mal, c’est même bien si l’on reste un jour ou deux après sa ʿOmra. Celui qui fait le ṭawāf, le saʿī, se coupe les cheveux puis part, n’a pas d’adieu à faire. Le Prophète ﷺ ne l’a pas ordonné à ceux qui faisaient la ʿOmra ; il l’a ordonné aux pèlerins du ḥajj : « Que personne ne parte avant que son dernier acte soit auprès de la Maison. »"),
 # ---------- Médine ----------
 (BO, '1b0a0908', 'medine', "Quel est le mérite de la prière à la Mosquée sacrée et à la Mosquée du Prophète ?",
  "Il est établi du Prophète ﷺ que la prière dans sa mosquée vaut mieux que mille prières ailleurs, sauf la Mosquée sacrée. Et dans le Musnad de l’imam Aḥmad, la prière à la Mosquée sacrée vaut cent mille prières ailleurs. Ainsi, la prière à la Mosquée sacrée vaut cent mille prières, et celle de la Mosquée du Prophète vaut mieux que mille prières ailleurs, sauf la Mosquée sacrée."),
 (BO, '5e058df4', 'medine', "En arrivant à Médine, je passe devant Qubāʾ : je m’y arrête pour prier ?",
  "Commence d’abord par la Mosquée du Prophète, c’est mieux, car elle est meilleure que Qubāʾ. Puis, une fois installé dans ton logement, purifie-toi et sors vers la mosquée de Qubāʾ : celui qui se purifie chez lui, se rend à la mosquée de Qubāʾ et y prie deux rakʿa, c’est comme s’il avait accompli une ʿOmra. Voilà le mieux. Mais si tu commences par Qubāʾ parce qu’elle est sur ta route, il n’y a pas de mal."),
 (BO, 'cfb1b5d6', 'medine', "La femme peut-elle prier dans la Rawḍa de la Mosquée du Prophète ?",
  "Oui, elle peut prier partout dans la mosquée, à condition de ne pas se presser parmi les hommes. Si elle ne peut y accéder qu’en se pressant parmi eux, qu’elle ne le fasse pas. Toute la Mosquée du Prophète a le même statut pour la récompense, y compris ses agrandissements. Il est établi du Prophète ﷺ : « Une prière dans ma mosquée que voici vaut mieux que mille prières ailleurs, sauf la mosquée de la Kaʿba. »"),
 (BO, 'ad0e5351', 'medine', "Prier de nombreuses prières de suite à la Mosquée du Prophète garantit-il son intercession ?",
  "(On lui demande : « Celui qui prie quatre-vingts prières de suite à la Mosquée du Prophète en arrivant à temps pour le takbīr d’ouverture aura l’intercession du Messager ﷺ » : est-ce authentique ?) Je ne connais rien de son authenticité. Mais l’intercession du Messager ﷺ a beaucoup d’autres causes, par exemple : répondre au muezzin, puis, à la fin de l’appel, prier sur le Prophète ﷺ et demander pour lui al-Wasīla ; son intercession lui devient alors acquise."),
]

# ---------- Cheikh Ṣāliḥ al-Fawzān ----------
# Site officiel (alfawzan.af.org.sa) hors service : certificat expiré depuis avril 2026.
# Audios tirés de « Fatāwā Nūr ʿalā ad-Darb », extraits et classés par l'équipe du projet
# Kibār al-ʿUlamāʾ, publiés sur archive.org (collection alfirdwsiy1433).
# Texte arabe = transcription automatique (Whisper) légèrement corrigée : À VÉRIFIER à l'écoute.
ITEMS += [
 (BO, '5173a150', 'ihram', "Je me suis parfumé avant l’iḥrām et l’odeur reste encore : est-ce permis ?",
  "C’est permis : si l’on s’est parfumé avant l’iḥrām et que la trace du parfum reste après l’iḥrām, il n’y a pas de mal. ʿĀʾisha (qu’Allah l’agrée) a dit : « C’est comme si je voyais encore l’éclat du musc dans la raie des cheveux du Messager d’Allah ﷺ alors qu’il était en iḥrām. »"),
 (BO, '8525dd6d', 'ihram', "Quand prononcer la talbiya : dans la mosquée ou une fois en voiture ?",
  "Les savants ont divergé sur le moment où commence l’iḥrām : certains disent dès que l’on fait la prière dans la mosquée, d’autres une fois monté dans la voiture. Le plus juste est de prononcer la talbiya une fois monté dans la voiture. Il n’est pas prescrit, en la prononçant, de se tourner vers la qibla ni de lever les mains, car cela n’est pas rapporté du Prophète ﷺ."),
 (BO, 'e540f0fa', 'tawaf', "J’ai oublié combien de tours j’ai faits au ṭawāf ou au saʿy : que faire ?",
  "Si l’on doute, on se fie à ce qui paraît le plus probable : si l’on pense plutôt avoir fait sept tours, on compte sept ; si l’on pense plutôt six, on compte six. Si aucun nombre ne l’emporte, on retient le plus petit, car c’est le certain. Pour le saʿy, l’erreur est rare, car il y a un repère : si l’on finit à aṣ-Ṣafā, on a forcément un tour de trop ou de moins ; si l’on finit à al-Marwa, on a juste ou un tour de trop. On ne fait pas de prosternation de l’oubli, ni pour le ṭawāf ni pour le saʿy."),
 (BO, '0cb8c6c7', 'sai', "Un aller de aṣ-Ṣafā à al-Marwa compte-t-il pour un tour ou l’aller-retour ?",
  "De aṣ-Ṣafā à al-Marwa, c’est un tour ; le retour de al-Marwa à aṣ-Ṣafā est le deuxième, et ainsi de suite jusqu’à sept tours, en terminant à al-Marwa et non à aṣ-Ṣafā. C’est ce qui est établi du Prophète ﷺ et sur quoi les musulmans s’accordent. Celui qui comptait l’aller-retour comme un seul tour par ignorance : son saʿy est valable, et seuls les sept premiers tours comptent."),
 (BO, '413b695a', 'sai', "Peut-on faire le saʿy à l’étage ou sur le toit du Masʿā ?",
  "Faire le saʿy en haut, sur le toit supérieur ou à l’étage du milieu, ne pose aucun problème. Le lieu du saʿy, c’est le sol et les étages bâtis au-dessus ; même si l’on construisait un quatrième ou un cinquième étage, il n’y aurait pas de mal, car l’espace au-dessus suit le sol. De même, le ṭawāf est valable sur le toit et à l’étage du milieu."),
 (BO, 'fc9c8142', 'sai', "J’ai fait ma ʿOmra sans me raser ni me raccourcir les cheveux : est-elle valable ?",
  "La ʿOmra est valable, car se raser ou se raccourcir les cheveux n’est pas un pilier de la ʿOmra, mais une obligation. Celui qui l’a oublié ou l’ignorait le fait dès qu’il s’en souvient ou l’apprend, sans péché. Si ce n’est plus possible, il doit sacrifier une bête en compensation (fidya), distribuée aux pauvres du Ḥaram."),
 (BO, '29990cfd', 'mecque', "Après ma ʿOmra, je quitte La Mecque tout de suite : dois-je faire le ṭawāf d’adieu ?",
  "Celui qui quitte La Mecque directement après sa ʿOmra n’a pas de ṭawāf d’adieu. La preuve : la mère des croyants ʿĀʾisha (qu’Allah l’agrée), après sa ʿOmra, est partie sans ṭawāf d’adieu, car le ṭawāf fait avant le saʿy suffit. Mais si l’on refait un ṭawāf en repassant par La Mecque, c’est un bien qui rapporte une récompense : ce n’est pas un ṭawāf d’adieu, mais un ṭawāf surérogatoire."),
 (BO, '7c2145e3', 'mecque', "« L’eau de Zamzam vaut pour ce pour quoi on la boit » : que signifie ce hadith ?",
  "Ce hadith est ḥasan (bon). Ce qui me paraît, et Allah sait mieux : l’eau de Zamzam vaut pour ce qui nourrit le corps. Si on la boit pour étancher sa soif, on est désaltéré ; pour calmer sa faim, on est rassasié ; si l’on s’en contentait à la place de la nourriture, elle suffirait. Quant à faire des invocations en la buvant, beaucoup de savants l’ont recommandé."),
 (BO, 'c0cb7592', 'medine', "Faut-il saluer le Prophète ﷺ face à sa tombe après chaque prière à Médine ?",
  "En faire une habitude, aller saluer le Prophète ﷺ après chaque prière, est une innovation, car les Compagnons ne le faisaient pas : Ibn ʿUmar ne le saluait qu’en revenant de voyage. Salue-le en arrivant, et salue-le quand tu veux repartir, cela suffit. Et se tourner vers la tombe de loin, à cinquante ou cent mètres, pour lui parler est une erreur : si tu veux le saluer, va te tenir devant la tombe et salue-le."),
]

FZ = 'fz'
FZ_EP = {'01510':'349','00035':'309','01560':'341'}
FZ_AR = {
 '01510':"الزعفران ليس من الطيب إذا جُعل في القهوة أو في غيرها، لا يعتبر من الطيب، لكن لا تضعه المرأة على بدنها ولا على ثيابها، لكن أن تشربه مع القهوة أو مع شراب آخر فلا أرى مانعًا من ذلك.",
 '00035':"ركعتا الطواف ليستا بواجبتين، والعمرة صحيحة إن شاء الله.",
 '02730':"الكلام في حال الطواف جائز، لكن الأولى للمسلم الذي يطوف ببيت الله أن يشتغل بالعبادة والذكر والدعاء، ولا يشتغل بالكلام؛ لأن اشتغاله بالكلام خلاف الأولى، لكنه لا يؤثر على صحة الطواف. الكلام المباح لا يؤثر على صحة الطواف وإن كان خلاف الأولى، الأولى أن يشتغل بذكر الله عز وجل.",
 '02881':"المعلوم أن من شروط صحة الطواف الموالاة بين الأشواط، وكذلك الاستمرار في الشوط الواحد حتى يكمله، إلا أنه يجوز للعذر أن يقطع الموالاة، كما لو أقيمت الصلاة وهو يطوف فإنه يصلي، ثم إذا سلّم يوالي بقية أشواط الطواف ويبني على ما مضى منها، وكذلك لو ضعف في أثناء الشوط واستراح قليلًا ثم واصل فلا حرج في ذلك إن شاء الله للحاجة. أما إذا قطع الموالاة من غير حاجة، أو مثلًا فصل بين الأشواط فصلًا طويلًا، فإنه بذلك لا بد من استئناف الطواف من أوله؛ لأنه أخلّ بالموالاة من غير عذر.",
 '01560':"الروضة الشريفة هي ما بين منبر الرسول صلى الله عليه وسلم وبيته، ولا علاقة لها بالقبر، فلا يجوز أن الإنسان يعتقد أنه يصلي عند القبر، وإنما يصلي في مسجد الرسول صلى الله عليه وسلم في روضته. قال صلى الله عليه وسلم: «صلاة في مسجدي هذا خير من ألف صلاة فيما سواه من المساجد إلا المسجد الحرام، وصلاة في المسجد الحرام بمائة ألف صلاة فيما سواه». فالصلاة إنما هي في مسجد الرسول صلى الله عليه وسلم وليست عند القبر، فلا يجوز للإنسان أن يعتقد هذا الاعتقاد؛ لأنه اعتقاد باطل، وقد نهى النبي صلى الله عليه وسلم عن الصلاة عند القبور.",
 '03101':"لم يثبت عن النبي صلى الله عليه وسلم في زيارة قبره حديث، وإنما الأحاديث الواردة في خصوص زيارة قبره عليه الصلاة والسلام كلها إما موضوعة مكذوبة أو ضعيفة متناهية الضعف، لا يجوز العمل بها. وإنما الثابت الحث على زيارة القبور عمومًا، كما قال صلى الله عليه وسلم: «كنت نهيتكم عن زيارة القبور فزوروها فإنها تذكر بالآخرة». الثابت عن النبي صلى الله عليه وسلم الحث على زيارة القبور لأجل الاعتبار والدعاء للأموات والاستغفار لهم، بدون سفر وبدون شد رحل. أما زيارة قبره صلى الله عليه وسلم بخصوصه فالأحاديث الواردة فيها إما واهية متناهية الضعف أو مكذوبة على النبي صلى الله عليه وسلم، كما بيّن ذلك أئمة الإسلام كالحافظ ابن حجر وشيخ الإسلام ابن تيمية والحافظ ابن عبد الهادي وغيرهم من أئمة الحديث.",
}
ITEMS += [
 (FZ, '01510', 'interdits', "La femme en iḥrām peut-elle consommer du safran ?",
  "Le safran, lorsqu’on le met dans le café ou ailleurs, n’est pas considéré comme un parfum. Mais la femme ne le met ni sur son corps ni sur ses vêtements. Le boire avec le café ou une autre boisson : je n’y vois pas d’empêchement."),
 (FZ, '00035', 'tawaf', "Ma sœur n’a pas prié les deux rakʿa du ṭawāf pendant sa ʿOmra : que devons-nous faire ?",
  "Les deux rakʿa du ṭawāf ne sont pas obligatoires, et la ʿOmra est valide, si Allah le veut."),
 (FZ, '02730', 'tawaf', "Parler de choses de la vie courante pendant le ṭawāf l’annule-t-il ?",
  "Parler pendant le ṭawāf est permis. Mais le mieux, pour le musulman qui tourne autour de la Maison d’Allah, est de s’occuper de l’adoration, du dhikr et de l’invocation, et non de discussions, car cela est contraire à ce qui est préférable. Cela n’affecte pas pour autant la validité du ṭawāf : la parole permise ne l’annule pas, même si c’est moins bien. Le mieux est de s’occuper du rappel d’Allah, exalté soit-Il."),
 (FZ, '02881', 'tawaf', "Peut-on faire une courte pause pendant le ṭawāf, puis reprendre ?",
  "Parmi les conditions de validité du ṭawāf, il y a la continuité entre les tours, et dans un même tour jusqu’à le terminer. Mais il est permis de l’interrompre pour une raison valable : si la prière commence pendant qu’il tourne, il prie, puis après le salām il continue les tours restants à partir de ce qu’il a déjà fait. De même, s’il se sent faible pendant un tour, se repose un peu puis continue, il n’y a pas de mal, si Allah le veut, en cas de besoin. Mais s’il interrompt sans besoin, ou laisse un long moment entre les tours, il doit recommencer le ṭawāf depuis le début, car il a rompu la continuité sans excuse."),
 (FZ, '01560', 'medine', "Prier dans la Rawḍa, est-ce prier auprès de la tombe du Prophète ﷺ ?",
  "La noble Rawḍa est l’espace entre le minbar du Messager ﷺ et sa maison : elle n’a pas de lien avec la tombe. Il n’est donc pas permis de croire que l’on prie auprès de la tombe : on prie dans la mosquée du Messager ﷺ, dans sa Rawḍa. Il a dit ﷺ : « Une prière dans ma mosquée que voici vaut mieux que mille prières dans les autres mosquées, sauf la Mosquée sacrée ; et une prière dans la Mosquée sacrée vaut cent mille prières ailleurs. » On prie donc dans la mosquée du Messager ﷺ, et non auprès de la tombe. Croire le contraire est une croyance fausse, car le Prophète ﷺ a interdit de prier auprès des tombes."),
]

# ---------- al-Fawzān : 2e série (transcription automatique relue) ----------
FZ_AR.update({
 '03167':"في المسجد الحرام يُغتفر فيه ما لا يُغتفر في غيره، لشدة الزحام وضرورة الناس، وكلما ضاق الأمر اتسع ولله الحمد، والمشقة تجلب التيسير.",
 '01332':"إذا حاذى الحجر الأسود وهو يطوف أو في بداية الطواف، فإن تيسر له أن يقبّله ويستلمه بيده ويقول: الله أكبر، فهذا أمر مستحب. وإن لم يتيسر له تقبيله فإنه يستلمه بيده، بمعنى أنه يمسكه ويقبّل يده. فإن لم يتيسر له هذا ولا ذاك بسبب الزحمة، لا التقبيل ولا الاستلام، فإنه إذا حاذاه يكبّر، يكبّر مرة واحدة، وإذا كرّر التكبير فلا بأس، ويشير إليه بيده ويكبّر.",
 '00814':"ارجع إلى أولادك لأنهم بحاجة إليك، فهذا هو الواجب عليك.",
 '00289':"الإحرام هو النية، نية الدخول في النسك؛ إذا نوى المسلم الدخول في النسك فقد أحرم، ويجتنب محظورات الإحرام من حين نيته الدخول في النسك. والمرأة ليس لها ثياب خاصة في الإحرام، لكنها تتجنب ثياب الزينة […]، وتلبس ما شاءت مما جرت عادة النساء بلبسه من غير زينة. فلها أن تحرم بالثياب التي جاءت بها من البلد، ولها أن تغيّرها بملابس أخرى، الأمر في هذا واسع.",
 '01495':"هذا جائز، والأكمل والأفضل أن يأتي بالعمرة في سفر مستقل، سواء كانت عن نفسه أو عن غيره. أما إذا خرج من مكة إلى الحل وأحرم بالعمرة ودخل فهذا جائز، لأن النبي صلى الله عليه وسلم أعمر عائشة من التنعيم؛ كانت في مكة فأخرجها مع أخيها عبد الرحمن إلى التنعيم فأحرمت بالعمرة. فهذا على الجواز، لكن الأكمل والأفضل والأولى أن يأتي بالعمرة بسفر مستقل.",
 '03145':"كيفية لبس المحرم للرداء أن يضعه على كتفيه ويستر به ظهره وصدره، فيكون عاتقاه مستورين، وإنما يبدو منه الضَّبع، وهو العضد والكتف، في حالة الطواف: طواف القدوم أو طواف العمرة. فإذا فرغ من الطواف فإنه يعيد الرداء على حالته قبل الطواف، بأن يجعله على كتفيه ويستر به ظهره وصدره.",
 '00360':"إذا أردت أن تنفع أخاك الميت فأولاً: تنظر هل عليه ديون أو حقوق للناس أو مظالم، فإنك تردّ هذه الحقوق أو المظالم إلى أهلها ليتخلص منها، هذا أهم شيء. الشيء الثاني: إذا أردت أن تقدّم له ما ينفعه عند الله سبحانه وتعالى فبما ورد به الدليل، وهو الدعاء له والاستغفار له، وكذلك الصدقة عنه، وكذلك الحج والعمرة عنه، كل هذه أعمال ورد الدليل بأنها تدخلها النيابة وأنه يصل ثوابها إلى الميت إذا تقبلها الله سبحانه وتعالى. أما قراءة القرآن عن الميت أو إهداء ثواب القراءة إلى الميت فهذا لم يرد به دليل عن النبي صلى الله عليه وسلم، وإذا لم يرد به دليل فإنه لا يُعمل به، وفيما شرعه النبي صلى الله عليه وسلم خير وكفاية ولله الحمد.",
 '02142':"هذا خطأ واضح، لأن النبي صلى الله عليه وسلم وقّت المواقيت لمن مرّ عليها وهو يريد الحج أو العمرة، وأمره أن يحرم منها. فلا يجوز لمن يريد الحج أو العمرة أن يتجاوز الميقات إلا وهو محرم، ولو كان يريد الإقامة في جدة أو في أي مكان قبل أداء النسك، فإنه يحرم من الميقات ويبقى بإحرامه. وإذا أحرم من جدة وقد تجاوز الميقات فإنه يكون قد ترك واجباً من واجبات الحج أو العمرة، يجب عليه أن يذبح فدية […] ولا يأكل منها شيئاً لأنها كفارة.",
})
ITEMS += [
 (FZ, '03145', 'ihram', "Comment porter le ridāʾ (le haut de l’iḥrām) en dehors du ṭawāf ?",
  "Le pèlerin pose le ridāʾ sur ses deux épaules et s’en couvre le dos et la poitrine : ses épaules restent couvertes. Il ne découvre l’épaule et le haut du bras (iḍṭibāʿ) que pendant le ṭawāf, celui de l’arrivée ou celui de la ʿOmra. Une fois le ṭawāf terminé, il remet le ridāʾ comme avant : sur les deux épaules, en couvrant le dos et la poitrine."),
 (FZ, '02142', 'ihram', "Passer le mīqāt sans iḥrām, rester trois jours chez un proche à Djeddah, puis entrer en iḥrām de là : est-ce permis ?",
  "C’est une erreur manifeste. Le Prophète ﷺ a fixé les mīqāt pour celui qui y passe en voulant faire le Ḥajj ou la ʿOmra, et lui a ordonné d’y entrer en iḥrām. Il n’est donc pas permis à celui qui veut faire le Ḥajj ou la ʿOmra de dépasser le mīqāt sans être en iḥrām, même s’il compte séjourner à Djeddah ou ailleurs avant ses rites : il entre en iḥrām au mīqāt et reste en iḥrām. S’il entre en iḥrām à Djeddah après avoir dépassé le mīqāt, il a délaissé une obligation : il doit sacrifier une bête en compensation (fidya), sans en manger, car c’est une expiation."),
 (FZ, '01332', 'tawaf', "Devant la Pierre noire, on dit « Allāhu akbar » une fois ou trois fois ?",
  "Quand on arrive au niveau de la Pierre noire, au début ou pendant le ṭawāf : si l’on peut l’embrasser et la toucher de la main en disant « Allāhu akbar », c’est recommandé. Si l’on ne peut pas l’embrasser, on la touche de la main puis on embrasse sa main. Si la foule empêche l’un comme l’autre, on la désigne de la main en arrivant à son niveau et l’on dit « Allāhu akbar » une seule fois ; et si l’on répète, il n’y a pas de mal."),
 (FZ, '00289', 'femmes', "La femme doit-elle changer de vêtements au mīqāt pour entrer en iḥrām ?",
  "L’iḥrām, c’est l’intention d’entrer dans le rite : dès que le musulman a cette intention, il est en iḥrām et évite les interdits de l’iḥrām. La femme n’a pas de vêtements particuliers pour l’iḥrām : elle évite les vêtements de parure et porte ce qu’elle veut parmi les vêtements habituels des femmes, sans ornement. Elle peut donc entrer en iḥrām avec les vêtements avec lesquels elle est venue de chez elle, ou en changer : la question est large."),
 (FZ, '03167', 'mecque', "À la Mosquée sacrée, une femme passe devant un homme qui prie : doit-il interrompre sa prière ?",
  "À la Mosquée sacrée, on tolère ce que l’on ne tolère pas ailleurs, à cause de la très forte affluence et du besoin des gens. Chaque fois que la situation devient étroite, elle s’élargit, louange à Allah : la difficulté amène la facilité.",
  "Autrement dit, le Cheikh n’exige pas d’interrompre la prière à cause de ce passage, vu la foule."),
 (FZ, '01495', 'mecque', "Après ma ʿOmra, puis-je sortir à at-Tanʿīm pour faire une ʿOmra pour un proche décédé ?",
  "C’est permis : le Prophète ﷺ a fait faire la ʿOmra à ʿĀʾisha depuis at-Tanʿīm. Elle était à La Mecque, et il l’a fait sortir avec son frère ʿAbd ar-Raḥmān jusqu’à at-Tanʿīm, où elle est entrée en iḥrām pour la ʿOmra. Mais le plus complet et le meilleur est de faire chaque ʿOmra lors d’un voyage à part, qu’elle soit pour soi ou pour quelqu’un d’autre."),
 (FZ, '00360', 'mecque', "Puis-je faire une ʿOmra et en offrir la récompense à mon frère décédé ?",
  "Si tu veux être utile à ton frère décédé, regarde d’abord s’il avait des dettes, des droits envers les gens ou des torts : rends-les à leurs ayants droit pour l’en libérer, c’est le plus important. Ensuite, offre-lui ce que les textes ont prouvé utile : l’invocation et la demande de pardon pour lui, l’aumône en son nom, ainsi que le Ḥajj et la ʿOmra en son nom. Ces œuvres peuvent être accomplies pour autrui et leur récompense lui parvient, si Allah les accepte. En revanche, réciter le Coran pour le défunt ou lui en offrir la récompense n’est pas rapporté du Prophète ﷺ : on ne le fait donc pas. Ce qu’il a enseigné suffit, louange à Allah."),
 (FZ, '00814', 'mecque', "Je suis venu pour la ʿOmra puis le Ḥajj, mais mes enfants me demandent de rentrer : que faire ?",
  "Rentre auprès de tes enfants, car ils ont besoin de toi : c’est cela qui est obligatoire pour toi."),
]
FZ_AR.update({
 '01876':"اللباس الشرعي للمرأة المسلمة هو ما يستر جسدها عن الرجال الذين ليسوا من محارمها، بأن تلبس من الثياب الضافي الذي يسترها ستراً كاملاً، ويكون غير ضيق يبيّن أحجام أعضائها، بل يكون فضفاضاً، ولا يكون فيه زينة تخرج بها إلى خارج البيت، لأن هذا هو التبرج المنهي عنه، تبرج بالزينة، ولا يكون فيه تشبه بالكافرات، بل يكون من لباس المسلمين، ولا يكون فيه شهرة ومخالفة لما جرت به عادة نساء البلد. وليس هو من ملابس الرجال، فلا يكون في لباسها تشبه بالرجال، فقد لعن النبي صلى الله عليه وسلم المتشبهات من النساء بالرجال، ولعن المتشبهين من الرجال بالنساء. وأما لباسها في الصلاة فإنه أكمل من ذلك، فإنها في الصلاة كلها عورة إلا وجهها، تكشفه عند محارمها وعند النساء في الصلاة، وإذا كان عندها رجال غير محارم فإنها تغطي جميع بدنها بما في ذلك الوجه.",
 '00884':"إذا كان مريضاً أو عاجزاً ويخاف من عدم إتمام النسك فله أن يشترط، أما إذا كان صحيحاً قوياً فإنه لا يشترط. ولكن إذا أحرم الإنسان بالنسك وجب عليه إكماله، قال الله سبحانه وتعالى: ﴿وأتموا الحج والعمرة لله﴾، ولا يجوز له أن يتحلل قبل إكمال مناسكه، إلا إذا كان عند الإحرام يخاف من عدم الإكمال واشترط وقال: فإن حبسني حابس فمحلي حيث حبستني، فأصابه ذلك الحابس، فله أن يتحلل ولا شيء عليه. أما ما دام لم يشترط فلا يجوز له أن يتحلل، بل يبقى في إحرامه حتى يؤدي النسك […]. وهذا الذي ذكره السائل أنه من غير عذر، مجرد تعب في الشوط الرابع من الطواف، فألغى العمرة وتحلل من إحرامه، فهذا غلط، ولا يتحلل، باقٍ عليه الإحرام ولو رفضه، فإنه لا يخرج منه، فعليه أن يعود إلى مكة ويقوم بإكمال مناسكها من طواف وسعي بين الصفا والمروة وحلق أو تقصير، لا تبرأ ذمته إلا بذلك. وإن كان حصل منه جماع في هذه الفترة فإنه يمضي في العمرة كما ذكرنا، ثم يعود إلى الميقات الذي أحرم منه فيحرم بعمرة ثانية قضاءً للعمرة الفاسدة، ويذبح هدياً، شاة […] ويوزعها.",
})
ITEMS += [
 (FZ, '00884', 'tawaf', "Fatigué au 4e tour du ṭawāf, j’ai arrêté ma ʿOmra et retiré l’iḥrām : que faire ?",
  "Celui qui est malade ou faible et craint de ne pas pouvoir finir peut poser une condition en entrant en iḥrām ; celui qui est en bonne santé ne le fait pas. Une fois en iḥrām, il faut terminer, car Allah dit : « Et accomplissez pour Allah le Ḥajj et la ʿOmra. » Sans condition posée, on ne peut pas se désacraliser avant la fin. Ici, arrêter pour une simple fatigue au quatrième tour est une erreur : l’iḥrām n’est pas levé, même si on l’a abandonné. Il doit retourner à La Mecque et terminer : ṭawāf, saʿy entre aṣ-Ṣafā et al-Marwa, puis rasage ou raccourcissement des cheveux. S’il a eu des rapports pendant ce temps, il termine cette ʿOmra, puis en refait une autre depuis son mīqāt pour remplacer celle qu’il a gâchée, et il sacrifie un mouton qu’il distribue."),
 (FZ, '01876', 'femmes', "Quelle tenue pour la femme, notamment dans les deux Mosquées saintes ?",
  "La tenue de la femme musulmane couvre son corps devant les hommes qui ne sont pas ses maḥram : un vêtement ample qui la couvre entièrement, pas serré au point de dessiner ses formes, sans parure quand elle sort de chez elle, car c’est l’exhibition interdite. Il ne doit pas imiter les vêtements des non-musulmanes ni ceux des hommes, ni chercher à se faire remarquer à l’encontre de l’habitude des femmes du pays : le Prophète ﷺ a maudit les femmes qui imitent les hommes et les hommes qui imitent les femmes. Pour la prière, la tenue est plus complète : tout son corps est ʿawra sauf le visage, qu’elle découvre devant ses maḥram et les femmes ; s’il y a des hommes étrangers, elle couvre tout son corps, visage compris."),
]
FZ_AR['02619']="تكرار العمرة في وقت متقارب هذا فيه ما فيه من التوقف وعدم المناسبة، فقد أنكره بعض العلماء، يعني فيه خلاف. ولو أن المسلم إذا أدى العمرة عن نفسه يدعو لوالديه ولأقاربه في طوافه وفي سعيه وفي غير ذلك من بقاع المسجد الحرام، هذا يكفي إن شاء الله، ونرجو أن يصلهم نفعه وبرّه. لكن إذا فعل ما ذكر السائل من تكرار العمرة له أولاً ثم لوالده ثم لوالدته فلا بأس بذلك وإن كان خلاف الأولى، ولكن إذا فعله فلا بد من إحرام مستقل لكل عمرة، بأن يخرج إلى الحل، إلى التنعيم أو غيره من الحل القريب من مكة، وليس شرطاً أن يعود إلى ميقات البلد الذي قدم منه. ميقات العمرة لمن هو داخل مكة الحل، ولو كان ليس من أهل مكة […]."
ITEMS += [
 (FZ, '02619', 'mecque', "Une ʿOmra pour moi, puis pour mon père et mon oncle : un seul iḥrām suffit-il ?",
  "Répéter la ʿOmra à intervalles rapprochés est discutable : certains savants l’ont désapprouvé. Si, pendant sa propre ʿOmra, on invoque pour ses parents et ses proches au ṭawāf, au saʿy et ailleurs dans la Mosquée sacrée, cela suffit, si Allah le veut, et l’on espère que le bien leur parvienne. Mais si l’on fait quand même une ʿOmra pour soi, puis pour son père, puis pour un autre, il n’y a pas de mal, même si c’est moins bien. Il faut alors un iḥrām à part pour chaque ʿOmra : on sort hors du Ḥaram, à at-Tanʿīm ou un autre endroit proche de La Mecque. Il n’est pas nécessaire de retourner au mīqāt de son pays : pour celui qui est à La Mecque, même s’il n’en est pas habitant, le mīqāt de la ʿOmra est hors du Ḥaram (al-ḥill)."),
]
FZ_AR['00767']="عملتم في الأول خطأ، وهو التيمم مع وجود الماء، والسيول طهور ولله الحمد، قال الله سبحانه وتعالى: ﴿وأنزلنا من السماء ماء طهوراً﴾، فالأصل في المياه وفي السيول أنها طهور، يُتوضأ بها ويُتطهر بها، فالتيمم مع وجودها غير صحيح، لقوله تعالى: ﴿فلم تجدوا ماء فتيمموا﴾، فجعل التيمم لمن لم يجد الماء، وأنتم تجدون الماء. أما ما دمتِ قد أعدتِ الصلاة وصليتِها ركعتين لأنك مسافرة لما وصلتِ إلى مكة فقد انتهى المقصود، وإن كان الوقت باقياً فإنها تكون أداءً […]، والحمد لله."
ITEMS += [
 (FZ, '00767', 'mecque', "En route vers La Mecque, j’ai fait le tayammum alors qu’il y avait de l’eau de pluie : ma prière compte-t-elle ?",
  "Vous avez d’abord commis une erreur : faire le tayammum alors qu’il y avait de l’eau. L’eau des torrents de pluie est pure, louange à Allah : Allah dit « Nous avons fait descendre du ciel une eau pure ». On peut donc faire ses ablutions avec. Le tayammum n’est permis qu’à celui qui ne trouve pas d’eau, car Allah dit : « …et que vous ne trouvez pas d’eau, alors faites le tayammum. » Mais puisque tu as refait la prière en arrivant à La Mecque, en deux rakʿa car tu étais en voyage, le but est atteint, louange à Allah."),
]
FZ_AR['02023']="لا يجوز تقديم السعي على الطواف، لأن النبي صلى الله عليه وسلم بدأ بالطواف أولاً، ثم سعى بين الصفا والمروة بعدما صلى ركعتين خلف المقام، وقال: «خذوا عني مناسككم». فتقديم السعي على الطواف لا يجوز، ولو فعله إنسان لم يصح، لأنه يشترط لصحة السعي أن يكون بعد طواف مشروع، فلو عكس وبدأ بالسعي ثم بالطواف لم يصح له إلا الطواف فقط. وإذا كان فعل هذا وتحلل من عمرته، فمعناه أنه ما أدى العمرة، هو باقٍ في إحرامه، لأنه بقي عليه ركن من أركان العمرة وهو السعي، فعليه أن يعيد ملابس الإحرام لأنه لا زال محرماً، ويخلع الملابس المخيطة، ويتجنب محظورات الإحرام، ويأتي بالعمرة التي أحرم بها في الأول لأنها لا زالت عليه. وإن كان فعل شيئاً من المحظورات فعليه فدية، شاة. وإن حصل جماع قبل السعي فسدت عمرته، فيمضي في فاسدها ويكملها كما ذكرنا، ثم عليه أن يحرم بعمرة قضاءً، مع ذبح شاة، أو بدنة على خلاف بين أهل العلم."
ITEMS += [
 (FZ, '02023', 'sai', "Peut-on faire le saʿy avant le ṭawāf ? Et si on l’a fait ?",
  "Il n’est pas permis de faire le saʿy avant le ṭawāf : le Prophète ﷺ a commencé par le ṭawāf, a prié deux rakʿa derrière le Maqām, puis a fait le saʿy entre aṣ-Ṣafā et al-Marwa, et il a dit : « Prenez de moi vos rites. » Celui qui inverse n’a de valable que le ṭawāf, car le saʿy doit venir après un ṭawāf. S’il s’est ensuite désacralisé, il n’a pas accompli sa ʿOmra et reste en iḥrām, car il lui manque un pilier, le saʿy. Il remet ses vêtements d’iḥrām, évite les interdits et termine sa ʿOmra. S’il a commis un interdit entre-temps, il doit une compensation : un mouton. S’il a eu des rapports avant le saʿy, sa ʿOmra est gâchée : il la termine quand même, puis en refait une autre en remplacement et sacrifie un mouton, ou un chameau selon certains savants."),
]
FZ_AR['00480']="أنتِ باقية على إحرامك بالعمرة الأولى، أما إحرامك بالعمرة الثانية والثالثة أو ما بعدها فهو إحرام غير صحيح، وأنتِ فيه لا زلتِ في العمرة الأولى، وهي باقية عليك، ولا زلتِ محرمة بها، فعليك الرجوع إلى مكة وأنتِ طاهرة من الحيض، والإتيان بالعمرة كاملة بطواف وسعي، وتقصّرين من رأسك، وبهذا تخرجين من النسك، وتُعذرين بالجهل الذي حصل منك في هذه الفترة الطويلة إن كان حصل منك مزاولة شيء من محظورات الإحرام. وما دمتِ لم تتزوجي حتى الآن، الحمد لله، لم يحصل ما يبطل العمرة ويفسدها، فعليك أن تفعلي ما ذكرنا لك. وعقد النكاح لا يصح إلا بعد أن تأتي بالعمرة التي أحرمتِ بها أول الأمر، فإذا فرغتِ من العمرة فإنه يجوز عقد النكاح بعد ذلك لأنك تحللتِ من الإحرام. […] قال النبي صلى الله عليه وسلم في المحرم: «لا يَنكح ولا يُنكح ولا يخطب»."
ITEMS += [
 (FZ, '00480', 'femmes', "J’ai fait la ʿOmra en ayant mes règles et suis repartie sans faire le ṭawāf, trois fois de suite : que faire ?",
  "Tu es toujours en iḥrām pour la première ʿOmra. Tes iḥrām pour la deuxième et la troisième ne sont pas valables : tu es encore dans la première, qui reste à ta charge. Tu dois retourner à La Mecque, en état de pureté, et accomplir la ʿOmra en entier : ṭawāf, saʿy, puis raccourcir tes cheveux. Tu sors alors de l’iḥrām, et tu es excusée pour ton ignorance pendant cette longue période si tu as commis un interdit de l’iḥrām. Puisque tu n’es pas encore mariée, louange à Allah, rien n’a gâché ta ʿOmra. Mais ton contrat de mariage n’est valable qu’après avoir terminé cette ʿOmra, car le Prophète ﷺ a dit de la personne en iḥrām : « Elle ne se marie pas, ne marie personne et ne fait pas de demande en mariage. »"),
]
FZ_AR['02840']="أما المحرم فلا يجوز له قتل الصيد، لا داخل الحرم ولا خارج الحرم، من حين يحرم إلى أن يحلّ، لقوله تعالى: ﴿يا أيها الذين آمنوا لا تقتلوا الصيد وأنتم حرم﴾ […] إلى قوله تعالى: ﴿وإذا حللتم فاصطادوا﴾. فالمحرم يحرم عليه قتل الصيد البري المأكول، لا في داخل الحرم ولا خارج الحرم. أما غير المحرم فيجوز له الاصطياد خارج الحرم، أما داخل الحرم فلا يجوز، لا يجوز قتل صيد الحرم لا للمحرم ولا لغير المحرم، لأن الحرم لا يُنفَّر صيده […] ﴿فجزاء مثل ما قتل من النعم﴾ إلى آخر الآية، ولأن هذا إتلاف، والإتلافات يستوي في ضمانها العمد والسهو عند جمهور أهل العلم. والمراد بالصيد هنا الصيد المأكول البري، من الطيور أو الظباء أو الأرانب أو غير ذلك مما يسمى صيداً مباحاً وأكله طيب. ومن دعس بسيارته بعض الطيور دون أن يكون متعمداً يجب عليه الجزاء على ما عليه أكثر أهل العلم، لأن هذا إتلاف، والإتلاف يستوي فيه العامد وغير العامد، إذا كانت هذه الطيور من الصيد المباح أكله."
ITEMS += [
 (FZ, '02840', 'mecque', "Chasser autour de La Mecque, ou écraser un oiseau en voiture dans le Ḥaram : quel est le jugement ?",
  "La personne en iḥrām n’a pas le droit de tuer du gibier, ni dans le Ḥaram ni en dehors, depuis son entrée en iḥrām jusqu’à sa sortie, car Allah dit : « Ô vous qui croyez, ne tuez pas de gibier pendant que vous êtes en iḥrām. » Celui qui n’est pas en iḥrām peut chasser hors du Ḥaram, mais pas à l’intérieur : le gibier du Ḥaram est interdit à tous, et on ne doit même pas l’effaroucher. Il s’agit du gibier terrestre que l’on mange : oiseaux, gazelles, lièvres… Celui qui écrase sans le vouloir de tels oiseaux avec sa voiture dans le Ḥaram doit une compensation, selon la majorité des savants, car c’est une destruction, et pour une destruction, l’acte volontaire et involontaire se valent."),
]
FZ_EP.update({'00289':'119','00360':'216','00480':'215','00767':'162','00814':'307','00884':'218','01332':'106','01495':'170','01876':'241','02142':'119','02840':'146','03145':'220','03167':'359'})
