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
 (FZ, '03101', 'medine', "Les hadiths qui encouragent à visiter la tombe du Prophète ﷺ sont-ils authentiques ?",
  "Aucun hadith n’est établi du Prophète ﷺ au sujet de la visite de sa tombe. Les hadiths rapportés spécifiquement à ce sujet sont tous soit inventés et mensongers, soit extrêmement faibles : on ne peut pas s’appuyer dessus. Ce qui est établi, c’est l’encouragement à visiter les tombes en général, comme il a dit ﷺ : « Je vous avais interdit de visiter les tombes ; visitez-les, car elles rappellent l’au-delà. » Il a encouragé à visiter les tombes pour en tirer leçon, invoquer pour les morts et demander pardon pour eux, sans voyager spécialement pour cela. Les hadiths sur la visite de sa tombe en particulier sont très faibles ou mensongers, comme l’ont expliqué les imams : al-Ḥāfiẓ Ibn Ḥajar, Shaykh al-Islām Ibn Taymiyya, al-Ḥāfiẓ Ibn ʿAbd al-Hādī et d’autres.",
  "À Médine, on se rend à la Mosquée du Prophète ﷺ pour y prier ; une fois sur place, on salue le Prophète ﷺ et ses deux compagnons (voir l’étape Masjid an-Nabawī)."),
]
