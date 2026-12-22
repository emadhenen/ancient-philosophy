import json, re, os, subprocess, html as H
B='/tmp/site'; SRC=B+'/src'
def sp(f):
    t=open(SRC+'/c/'+f+'.html',encoding='utf-8').read()
    en,ar=t.split('<!--AR-->'); return en.strip(),ar.strip()
def Q(qe,qa,oe,oa,a,we,wa): return {'q':{'en':qe,'ar':qa},'o':{'en':oe,'ar':oa},'a':a,'w':{'en':we,'ar':wa}}
def b(e,a): return {'en':e,'ar':a}
groups=[
 {'id':'start','t':b('Begin','البداية'),'d':b('What philosophy is, and why a servant of the Church should study it.','ما الفلسفة، ولماذا يدرسها خادم الكنيسة.')},
 {'id':'pre','t':b('Part I · The Presocratics','الجزء الأول · فلاسفة ما قبل سقراط'),'d':b('From myth to reason: the first Greek thinkers ask what everything is made of.','من الأسطورة إلى العقل: أوائل المفكرين اليونانيين يسألون مِمَّ يتكوّن كل شيء.')},
 {'id':'classical','t':b('Part II · Classical Athens','الجزء الثاني · أثينا الكلاسيكية'),'d':b('Socrates, Plato and Aristotle: the three giants of Greek philosophy.','سقراط وأفلاطون وأرسطو: عمالقة الفلسفة اليونانية الثلاثة.')},
 {'id':'hell','t':b('Part III · The Hellenistic schools','الجزء الثالث · المدارس الهلنستية'),'d':b('Philosophy as therapy for the soul: Cynics, Epicureans, Sceptics and Stoics.','الفلسفة علاجًا للنفس: الكلبيون والأبيقوريون والشكاك والرواقيون.')},
 {'id':'heirs','t':b('Part IV · The heirs','الجزء الرابع · الورثة'),'d':b('How the Church Fathers, the Islamic world and medieval Europe received Greek philosophy.','كيف استقبل آباء الكنيسة والعالم الإسلامي وأوروبا الوسيطة الفلسفة اليونانية.')},
]
M=[
('intro','start','Φ','Why study philosophy?','لماذا ندرس الفلسفة؟','Wisdom, humility and love: philosophy as a way of life','الحكمة والاتضاع والمحبة: الفلسفة طريقة حياة',b('Lecture 1 · Introduction','المحاضرة ١ · مقدمة')),
('milesians','pre','Θ','The Milesians','فلاسفة ملطية','Thales, Anaximander, Anaximenes: what is everything made of?','طاليس وأنكسيمندر وأنكسيمانس: مِمَّ يتكوّن كل شيء؟',None),
('pythagoras','pre','Π','Pythagoras and Xenophanes','فيثاغورس وأكسينوفان','Number, harmony, the soul, and the critique of the gods','العدد والتناغم والنفس ونقد الآلهة',None),
('heraclitus','pre','Λ','Heraclitus, Parmenides, Zeno','هيراقليطس وبارمنيدس وزينون','Flux and the Logos against changeless Being','التغيّر واللوجوس في مواجهة الوجود الثابت',None),
('pluralists','pre','Α','Pluralists, atomists, Sophists','التعدديون والذريون والسفسطائيون','Empedocles, Anaxagoras, Democritus, Protagoras','إمبيدوكليس وأنكساغوراس وديمقريطس وبروتاغوراس',None),
('socrates','classical','Σ','Socrates','سقراط','The ideal philosopher: wisdom, method, the care of the soul','الفيلسوف المثالي: الحكمة والمنهج والعناية بالنفس',b('Lecture 2 · Socrates','المحاضرة ٢ · سقراط')),
('plato-meta','classical','Ι','Plato: Being and the Forms','أفلاطون: الوجود والمُثُل','Being and Becoming, the Craftsman, the Cave','الوجود والصيرورة، الصانع، الكهف',b('Lecture 3 · Plato’s metaphysics','المحاضرة ٣ · ميتافيزيقا أفلاطون')),
('plato-know','classical','Ε','Plato: knowledge','أفلاطون: المعرفة','The Divided Line, perplexity, recollection, the midwife','الخط المقسوم، الحيرة، التذكّر، القابلة',b('Lecture 4 · Plato’s epistemology','المحاضرة ٤ · نظرية المعرفة عند أفلاطون')),
('plato-soul','classical','Ψ','Plato: the soul','أفلاطون: النفس','Dualism, the three parts of the soul, virtue as health','الثنائية، أجزاء النفس الثلاثة، الفضيلة صحةً للنفس',b('Lecture 5 · Plato on the soul','المحاضرة ٥ · أفلاطون والنفس')),
('aristotle','classical','Τ','Aristotle','أرسطو','Soul and body, matter and form, the four causes, the good life','النفس والجسد، المادة والصورة، العلل الأربع، الحياة الصالحة',b('Lecture 6 · Aristotle','المحاضرة ٦ · أرسطو')),
('hellenistic','hell','Κ','Cynics, Epicureans, Sceptics','الكلبيون والأبيقوريون والشكاك','Three therapies for the soul after Alexander','ثلاثة علاجات للنفس بعد الإسكندر',None),
('stoics','hell','Ζ','The Stoics','الرواقيون','Virtue, the Logos, and what is “up to us”','الفضيلة واللوجوس وما هو «في مقدورنا»',b('Lecture 7 · Stoicism','المحاضرة ٧ · الرواقية')),
('clement','heirs','Χ','Clement of Alexandria','كليمندس السكندري','Christianity, the true philosophy','المسيحية هي الفلسفة الحقيقية',b('Lecture 8 · Clement of Alexandria','المحاضرة ٨ · كليمندس السكندري')),
('plotinus','heirs','Ἕ','Plotinus and Neoplatonism','أفلوطين والأفلاطونية المحدثة','The One, Intellect and Soul; the ascent to likeness with God','الواحد والعقل والنفس؛ الصعود إلى التشبّه بالله',b('Lecture 9 · Plotinus','المحاضرة ٩ · أفلوطين')),
('origen','heirs','Ω','Origen','أوريجانوس','Spoiling the Egyptians: Scripture first, philosophy as handmaid','سلب المصريين: الكتاب أولًا والفلسفة خادمة',b('Lecture 10 · Origen','المحاضرة ١٠ · أوريجانوس')),
('islamic','heirs','ع','Philosophy in the Islamic world','الفلسفة في العالم الإسلامي','Falsafa, kalam, taqlid and Sufism','الفلسفة والكلام والتقليد والتصوف',b('Lecture 11 · The Islamic world','المحاضرة ١١ · العالم الإسلامي')),
('medieval','heirs','✠','Medieval Europe','أوروبا في العصور الوسطى','Scholastics, Aquinas’ Five Ways, sacred and secular','المدرسيون، طرق الأكويني الخمس، المقدس والدنيوي',b('Lecture 12 · Medieval Europe','المحاضرة ١٢ · أوروبا الوسيطة')),
]
QZ={
'intro':[
 Q('For the ancients, philosophy was above all…','كانت الفلسفة عند القدماء قبل كل شيء…',['A way of life aimed at wisdom and the good life','A purely academic subject','A branch of mathematics','A set of arguments against religion'],['طريقة حياة غايتها الحكمة والحياة الصالحة','مادة أكاديمية بحتة','فرعًا من الرياضيات','مجموعة حجج ضد الدين'],0,'Ancient philosophy was therapeutic: “the love of wisdom” lived out, not only discussed.','كانت الفلسفة القديمة علاجية: «محبة الحكمة» تُعاش ولا تُناقش فقط.'),
 Q('The word “philosophy” means…','كلمة «فلسفة» تعني…',['Love of wisdom','Science of nature','Study of God','Art of speaking'],['محبة الحكمة','علم الطبيعة','دراسة الله','فن الخطابة'],0,'philo (love) + sophia (wisdom).','فيلو (محبة) + صوفيا (حكمة).'),
 Q('Why should a Christian servant study ancient philosophy?','لماذا يدرس الخادم المسيحي الفلسفة القديمة؟',['The Fathers wrote in its language and engaged with it','It replaces Scripture','It proves every doctrine','It is required for ordination'],['لأن الآباء كتبوا بلغتها وتفاعلوا معها','لأنها تحل محل الكتاب المقدس','لأنها تثبت كل عقيدة','لأنها شرط للرسامة'],0,'To read the Fathers, and to serve people who ask the same timeless questions.','لنقرأ الآباء، ولنخدم أناسًا يسألون الأسئلة الخالدة نفسها.')],
'milesians':[
 Q('Thales said the archē (first principle) of all things is…','قال طاليس إن الأصل (الأرخي) لكل شيء هو…',['Water','Air','Fire','Number'],['الماء','الهواء','النار','العدد'],0,'Thales: water. Anaximenes: air. Anaximander: the apeiron.','طاليس: الماء. أنكسيمانس: الهواء. أنكسيمندر: اللامحدود.'),
 Q('Anaximander’s first principle was…','الأصل عند أنكسيمندر هو…',['The apeiron, the boundless','Earth','Atoms','The Forms'],['الأبيرون، اللامحدود','التراب','الذرات','المُثُل'],0,'Something without limits from which the opposites separate.','شيء بلا حدود تنفصل عنه الأضداد.'),
 Q('What was new about the Milesians?','ما الجديد عند فلاسفة ملطية؟',['They explained nature by natural causes, not myths','They wrote long dialogues','They founded the Academy','They rejected all change'],['فسّروا الطبيعة بعلل طبيعية لا بالأساطير','كتبوا محاورات طويلة','أسسوا الأكاديمية','أنكروا كل تغيّر'],0,'The move “from mythos to logos”.','الانتقال «من الأسطورة إلى العقل».')],
'pythagoras':[
 Q('For the Pythagoreans the world is ultimately…','العالم عند الفيثاغوريين في النهاية…',['Number and harmony','Water','Atoms and void','Illusion'],['عدد وتناغم','ماء','ذرات وخلاء','وهم'],0,'Musical ratios showed them that order is mathematical.','أظهرت لهم النِّسب الموسيقية أن النظام رياضي.'),
 Q('Xenophanes criticised Homer’s gods because…','انتقد أكسينوفان آلهة هوميروس لأن…',['Humans make gods in their own image','They were too few','They were too abstract','They were not Greek'],['البشر يصنعون الآلهة على صورتهم','عددها قليل','مجردة جدًا','ليست يونانية'],0,'“If oxen could draw, they would draw gods like oxen.”','«لو كان للثيران أيدٍ لرسمت الآلهة على هيئة ثيران».'),
 Q('Pythagoras taught that the soul…','علّم فيثاغورس أن النفس…',['Is immortal and passes into other bodies','Dies with the body','Is made of atoms','Is the heart'],['خالدة وتنتقل إلى أجساد أخرى','تموت مع الجسد','مكوّنة من ذرات','هي القلب'],0,'Transmigration, which the Church Fathers rejected.','التناسخ، وقد رفضه آباء الكنيسة.')],
'heraclitus':[
 Q('“You cannot step into the same river twice” expresses…','«لا تنزل النهر نفسه مرتين» تعبّر عن…',['Heraclitus’ doctrine of flux','Parmenides’ unchanging Being','Zeno’s paradoxes','Atomism'],['تعليم هيراقليطس عن التغيّر','وجود بارمنيدس الثابت','مفارقات زينون','المذهب الذري'],0,'Everything flows, yet a Logos orders the change.','كل شيء يجري، لكن لوجوسًا يضبط التغيّر.'),
 Q('For Heraclitus the Logos is…','اللوجوس عند هيراقليطس هو…',['The rational order common to all things','A Greek god','A kind of atom','The human tongue only'],['النظام العاقل المشترك بين كل الأشياء','إله يوناني','نوع من الذرات','لسان الإنسان فقط'],0,'The word John 1 would fill with new meaning.','الكلمة التي سيملؤها يوحنا ١ بمعنى جديد.'),
 Q('Parmenides argued that…','قال بارمنيدس إن…',['What is, is; change and non-being are illusion','Everything is fire','Number is all','Pleasure is the good'],['الموجود موجود؛ والتغيّر واللاوجود وهم','كل شيء نار','العدد هو كل شيء','اللذة هي الخير'],0,'Zeno’s paradoxes were written to defend him.','كتب زينون مفارقاته دفاعًا عنه.')],
'pluralists':[
 Q('Empedocles’ two forces were…','القوتان عند إمبيدوكليس هما…',['Love and Strife','Mind and Matter','Hot and Cold','Atoms and Void'],['المحبة والنزاع','العقل والمادة','الحار والبارد','الذرات والخلاء'],0,'They mix and separate the four roots: earth, water, air, fire.','تمزجان الجذور الأربعة وتفصلانها: التراب والماء والهواء والنار.'),
 Q('Anaxagoras said the cosmos is ordered by…','قال أنكساغوراس إن الكون ينظمه…',['Nous, Mind','Chance','Number','Strife'],['النوس، العقل','الصدفة','العدد','النزاع'],0,'Socrates was excited by this and then disappointed.','تحمّس سقراط لهذا ثم خاب أمله.'),
 Q('“Man is the measure of all things” was said by…','«الإنسان مقياس كل شيء» قالها…',['Protagoras','Democritus','Thales','Plato'],['بروتاغوراس','ديمقريطس','طاليس','أفلاطون'],0,'The Sophists’ relativism, which Socrates challenged.','نسبية السفسطائيين التي تحدّاها سقراط.')],
'socrates':[
 Q('Socrates’ wisdom, according to the Apology, lay in…','حكمة سقراط حسب «الدفاع» كانت في…',['Not thinking he knew what he did not know','Knowing everything','Winning every argument','Teaching for money'],['أنه لا يظن أنه يعرف ما لا يعرفه','معرفة كل شيء','الفوز في كل جدال','التعليم مقابل المال'],0,'The oracle’s riddle and his mission of questioning.','لغز الوحي ورسالته في السؤال.'),
 Q('The Socratic method (elenchus) works by…','يعمل المنهج السقراطي (الإلنخوس) عن طريق…',['Questions that expose contradictions','Long lectures','Mathematical proofs','Appeals to authority'],['أسئلة تكشف التناقضات','محاضرات طويلة','براهين رياضية','الاحتكام إلى السلطة'],0,'Leading the partner to aporia and then to deeper understanding.','قيادة المحاوِر إلى الحيرة ثم إلى فهم أعمق.'),
 Q('Justin Martyr said Socrates…','قال يوستينوس الشهيد إن سقراط…',['Knew Christ in part through the Logos','Was a demon','Was an atheist in the modern sense','Wrote the Gospels'],['عرف المسيح جزئيًا من خلال اللوجوس','كان شيطانًا','كان ملحدًا بالمعنى الحديث','كتب الأناجيل'],0,'Second Apology 10: those who lived with reason were Christians before Christ.','الدفاع الثاني ١٠: الذين عاشوا بحسب اللوجوس كانوا مسيحيين قبل المسيح.')],
'plato-meta':[
 Q('For Plato, the world we see is the world of…','العالم الذي نراه عند أفلاطون هو عالم…',['Becoming, an image of Being','Pure Being','Atoms','Illusion with no relation to truth'],['الصيرورة، صورة للوجود','الوجود الخالص','الذرات','وهم لا علاقة له بالحق'],0,'Timaeus: the cosmos is a likeness (eikōn) of an eternal model.','طيماوس: الكون صورة (أيقونة) لنموذج أزلي.'),
 Q('In the Allegory of the Cave, the shadows represent…','في رمز الكهف، الظلال تمثل…',['Opinion about images of things','The Forms','The Good','Mathematics'],['الظن في صور الأشياء','المُثُل','الخير','الرياضيات'],0,'The prisoner must turn around and climb toward the sun, the Good.','على السجين أن يستدير ويصعد نحو الشمس، الخير.'),
 Q('The Fathers’ main correction of the Timaeus was…','التصحيح الرئيسي للآباء على طيماوس هو…',['God creates from nothing; there is no eternal matter','There is no creator','The world is evil','There are many gods'],['الله يخلق من العدم؛ لا مادة أزلية','لا يوجد خالق','العالم شر','توجد آلهة كثيرة'],0,'Plato’s Craftsman shapes pre-existing matter; the Christian God creates ex nihilo.','صانع أفلاطون يشكّل مادة سابقة؛ أما الله المسيحي فيخلق من العدم.')],
'plato-know':[
 Q('At the top of the Divided Line is…','في أعلى الخط المقسوم…',['Noēsis, understanding of the Forms','Eikasia, imagining','Pistis, belief','Doxa, opinion'],['النوئيسيس، تعقّل المُثُل','الإيكازيا، التخيّل','البيستيس، الاعتقاد','الدوكسا، الظن'],0,'The line runs from images to the Good itself.','يمتد الخط من الصور إلى الخير ذاته.'),
 Q('Anamnēsis means that learning is…','الأنامنيسيس تعني أن التعلّم هو…',['Recollection of what the soul already knew','Copying the teacher','Sense experience only','Impossible'],['تذكّر ما عرفته النفس من قبل','نسخ ما يقوله المعلم','خبرة حسية فقط','مستحيل'],0,'Shown in the Meno with the slave boy and the geometry problem.','ظهر في «مينون» مع الغلام ومسألة الهندسة.'),
 Q('Socrates called himself a midwife because…','سمّى سقراط نفسه قابلة لأنه…',['He helps others give birth to their own understanding','He was a physician','He taught children','He knew all answers'],['يساعد غيره على ولادة فهمهم الخاص','كان طبيبًا','علّم الأطفال','عرف كل الإجابات'],0,'Theaetetus: he tests whether the “child” is true or a phantom.','ثياتيتوس: يمتحن هل «المولود» حق أم شبح.')],
'plato-soul':[
 Q('Plato’s three parts of the soul are…','أجزاء النفس الثلاثة عند أفلاطون…',['Reason, spirit (thymos), appetite','Mind, body, spirit','Memory, will, love','Earth, water, fire'],['العقل، الغضب (الثيموس)، الشهوة','العقل، الجسد، الروح','الذاكرة، الإرادة، المحبة','التراب، الماء، النار'],0,'The charioteer image of the Phaedrus.','صورة سائق العربة في «فايدروس».'),
 Q('For Plato, virtue is…','الفضيلة عند أفلاطون…',['The health and harmony of the soul','Obeying the laws only','Pleasure','Wealth'],['صحة النفس وتناغمها','طاعة القوانين فقط','اللذة','الغنى'],0,'Each part does its own work under reason.','كل جزء يعمل عمله تحت قيادة العقل.'),
 Q('Which of Plato’s ideas did the Fathers reject?','أيّ أفكار أفلاطون رفضها الآباء؟',['The soul’s pre-existence and that the body is a prison','The soul’s importance','Virtue','The existence of truth'],['وجود النفس السابق وأن الجسد سجن','أهمية النفس','الفضيلة','وجود الحق'],0,'Body and soul together make the human person, created and to be raised.','الجسد والنفس معًا يكوّنان الإنسان، المخلوق والذي سيقوم.')],
'aristotle':[
 Q('Aristotle defines the soul as…','يعرّف أرسطو النفس بأنها…',['The form (first actuality) of a living body','A prisoner in the body','A fine kind of air','Number'],['صورة الجسد الحي (كماله الأول)','سجينة في الجسد','نوع لطيف من الهواء','عدد'],0,'Hylomorphism: soul is to body as form to matter.','الهيلومورفية: النفس للجسد كالصورة للمادة.'),
 Q('Which is NOT one of the four causes?','أيّ مما يلي ليس من العلل الأربع؟',['Accidental cause','Material','Formal','Final'],['العلة العَرَضية','المادية','الصورية','الغائية'],0,'Material, formal, efficient and final (telos).','المادية والصورية والفاعلة والغائية (التيلوس).'),
 Q('Aristotle’s three kinds of soul are…','أنواع النفس الثلاثة عند أرسطو…',['Nutritive, sensitive, rational','Gold, silver, bronze','Reason, spirit, appetite','Earth, air, fire'],['الغاذية، الحاسّة، العاقلة','الذهبية، الفضية، النحاسية','العقل، الغضب، الشهوة','التراب، الهواء، النار'],0,'Plants, animals and humans, nested like shapes.','النبات والحيوان والإنسان، متداخلة كالأشكال.')],
'hellenistic':[
 Q('Diogenes of Sinope is the model of the…','ديوجين السينوبي نموذج…',['Cynics','Stoics','Epicureans','Sceptics'],['الكلبيين','الرواقيين','الأبيقوريين','الشكاك'],0,'Living “according to nature” as a public protest.','العيش «وفق الطبيعة» احتجاجًا علنيًا.'),
 Q('Epicurus’ goal was…','غاية أبيقور كانت…',['Ataraxia, freedom from disturbance','Wild pleasure','Political power','Martyrdom'],['الأتاراكسيا، التحرر من الاضطراب','اللذة الجامحة','السلطة السياسية','الاستشهاد'],0,'Simple pleasures, friendship and no fear of death or gods.','لذات بسيطة وصداقة وعدم الخوف من الموت أو الآلهة.'),
 Q('The Sceptics recommended epochē, which means…','أوصى الشكاك بالإيبوخي، وتعني…',['Suspending judgement','Total certainty','Self-control','Prayer'],['تعليق الحكم','اليقين الكامل','ضبط النفس','الصلاة'],0,'Suspending judgement was meant to bring peace of mind.','كان تعليق الحكم وسيلة لسلام النفس.')],
'stoics':[
 Q('For the Stoics, the only true good is…','الخير الحقيقي الوحيد عند الرواقيين…',['Virtue','Health','Wealth','Reputation'],['الفضيلة','الصحة','الغنى','السمعة'],0,'Health, wealth and the rest are “indifferents” (adiaphora).','الصحة والغنى وغيرها «أمور غير فارقة» (أديافورا).'),
 Q('Epictetus says that what is “up to us” (eph’ hēmin) is…','يقول إبكتيتوس إن ما «في مقدورنا» هو…',['Our judgements, choices and desires','Our body and property','Other people’s opinions','The weather'],['أحكامنا واختياراتنا ورغباتنا','جسدنا وممتلكاتنا','آراء الآخرين','الطقس'],0,'Enchiridion 1: everything else is not up to us.','المختصر ١: كل ما عدا ذلك ليس في مقدورنا.'),
 Q('“Logos spermatikos” means…','«اللوجوس سبيرماتيكوس» يعني…',['Seeds of the divine Reason in all things','A kind of plant','The Stoic school building','Fate as blind chance'],['بذور العقل الإلهي في كل شيء','نوع من النبات','مبنى المدرسة الرواقية','القدر كصدفة عمياء'],0,'Justin used it to explain truth found among the pagans.','استخدمه يوستينوس لتفسير الحق الموجود عند الوثنيين.')],
'clement':[
 Q('Clement called Greek philosophy…','سمّى كليمندس الفلسفة اليونانية…',['A schoolmaster to bring the Greeks to Christ','The work of demons only','Useless','Equal to Scripture'],['مؤدِّبًا يقود اليونانيين إلى المسيح','عمل الشياطين فقط','بلا فائدة','مساوية للكتاب'],0,'As the Law was for the Hebrews (Stromata 1.5).','كما كان الناموس لليهود (المتفرقات ١: ٥).'),
 Q('For Clement, the true “gnostic” is…','«الغنوسي» الحقيقي عند كليمندس…',['The mature Christian who knows God in love','A member of a secret sect','A pagan philosopher','Someone without faith'],['المسيحي الناضج الذي يعرف الله في المحبة','عضو في فرقة سرية','فيلسوف وثني','شخص بلا إيمان'],0,'Against the Gnostics, he reclaims the word for the Church.','في مواجهة الغنوسيين استعاد الكلمة للكنيسة.'),
 Q('Clement’s goal of the good life is…','غاية الحياة الصالحة عند كليمندس…',['Likeness to God','Pleasure','Fame','Wealth'],['التشبّه بالله','اللذة','الشهرة','الغنى'],0,'Plato’s homoiōsis theō, filled with Christian meaning.','«التشبّه بالله» الأفلاطوني بمعنى مسيحي جديد.')],
'plotinus':[
 Q('Plotinus’ three principles (hypostases) are…','الأقانيم الثلاثة عند أفلوطين…',['The One, Intellect, Soul','Father, Son, Spirit','Earth, water, fire','Reason, spirit, appetite'],['الواحد، العقل، النفس','الآب، الابن، الروح','التراب، الماء، النار','العقل، الغضب، الشهوة'],0,'Not the Trinity: they form a descending hierarchy.','ليست الثالوث: إنها تراتبية نازلة.'),
 Q('For Plotinus evil is…','الشر عند أفلوطين…',['An absence or privation of good','A second god','Matter created by God as evil','An illusion of the senses only'],['غياب الخير أو حرمانه','إله ثانٍ','مادة خلقها الله شريرة','وهم حسي فقط'],0,'An idea the Fathers (e.g. Athanasius, Augustine) also used.','فكرة استخدمها الآباء أيضًا (مثل أثناسيوس وأغسطينوس).'),
 Q('“Apophatic” theology speaks of God by…','اللاهوت «الأبوفاتي» يتكلم عن الله بطريقة…',['Saying what God is not','Describing God’s body','Counting God’s names','Ignoring God'],['قول ما ليس هو الله','وصف جسد الله','إحصاء أسماء الله','تجاهل الله'],0,'Negation, because God is beyond all our concepts.','النفي، لأن الله فوق كل مفاهيمنا.')],
'origen':[
 Q('“Spoiling the Egyptians” means…','«سلب المصريين» يعني…',['Taking what is good from pagan learning for God’s service','Rejecting all Greek learning','Conquering Egypt','Allegorising the Exodus only'],['أخذ النافع من العلم الوثني لخدمة الله','رفض كل العلم اليوناني','غزو مصر','الرمزية في الخروج فقط'],0,'Letter to Gregory: gold for the Tabernacle, with the warning of golden calves.','رسالة إلى غريغوريوس: ذهب للخيمة، مع التحذير من العجول الذهبية.'),
 Q('Origen’s three senses of Scripture are…','معاني الكتاب الثلاثة عند أوريجانوس…',['Literal, moral, spiritual','Greek, Latin, Coptic','Past, present, future','Old, new, final'],['الحرفي، الأخلاقي، الروحي','اليوناني، اللاتيني، القبطي','الماضي، الحاضر، المستقبل','القديم، الجديد، الأخير'],0,'Body, soul and spirit of the text.','جسد النص ونفسه وروحه.'),
 Q('Unlike Plotinus, in Origen the ascent of the soul begins with…','على عكس أفلوطين، يبدأ صعود النفس عند أوريجانوس…',['What God has done for us in Christ','The soul’s own effort alone','Mathematics','Political life'],['بما صنعه الله لنا في المسيح','بجهد النفس وحدها','بالرياضيات','بالحياة السياسية'],0,'God makes the first move; the journey is within the Church.','الله يبادر؛ والرحلة داخل الكنيسة.')],
'islamic':[
 Q('Why does the course prefer “philosophy in the Islamic world”?','لماذا يفضّل المقرر عبارة «الفلسفة في العالم الإسلامي»؟',['Its thinkers included Christians and Jews and wrote in several languages','It was all written in Arabic by Muslims','It had no Greek influence','It ended in the 9th century'],['لأن مفكريها شملوا مسيحيين ويهودًا وكتبوا بعدة لغات','لأنها كُتبت كلها بالعربية على أيدي مسلمين','لأنه لا تأثير يوناني فيها','لأنها انتهت في القرن التاسع'],0,'E.g. Hunayn ibn Ishaq (Christian) and Maimonides (Jewish).','مثل حنين بن إسحاق (مسيحي) وابن ميمون (يهودي).'),
 Q('Averroes answered al-Ghazali’s “Incoherence of the Philosophers” with…','ردّ ابن رشد على «تهافت الفلاسفة» للغزالي بكتاب…',['The Incoherence of the Incoherence','The Guide for the Perplexed','The Masnavi','The Summa Theologica'],['تهافت التهافت','دلالة الحائرين','المثنوي','الخلاصة اللاهوتية'],0,'A defence of Aristotle.','دفاع عن أرسطو.'),
 Q('Many falasifa held that taqlid (accepting authority) gives…','رأى كثير من الفلاسفة أن التقليد يعطي…',['Belief, but not knowledge','Certain knowledge','Mystical union','Nothing at all'],['ظنًّا لا علمًا','علمًا يقينيًا','اتحادًا صوفيًا','لا شيء على الإطلاق'],0,'Echoing Plato’s distinction between doxa and epistēmē.','صدى لتمييز أفلاطون بين الدوكسا والإبستيمي.')],
'medieval':[
 Q('The trivium consisted of…','تكوّنت الفنون الثلاثة من…',['Grammar, logic, rhetoric','Arithmetic, geometry, music','Philosophy, theology, law','Latin, Greek, Hebrew'],['النحو، المنطق، البلاغة','الحساب، الهندسة، الموسيقى','الفلسفة، اللاهوت، القانون','اللاتينية، اليونانية، العبرية'],0,'The quadrivium: arithmetic, geometry, music, astronomy.','الأربعة: الحساب والهندسة والموسيقى والفلك.'),
 Q('Aquinas’ first “Way” argues from…','يبدأ «الطريق الأول» عند الأكويني من…',['Motion, to a first unmoved mover','Beauty','Conscience','Miracles'],['الحركة إلى محرّك أول لا يتحرك','الجمال','الضمير','المعجزات'],0,'Built on Aristotle’s physics of potentiality and actuality.','مبني على فيزياء أرسطو في القوة والفعل.'),
 Q('According to the lecture, modern atheism became possible when…','بحسب المحاضرة، صار الإلحاد الحديث ممكنًا حين…',['The sacred was separated from the secular','Universities were founded','Aristotle was translated','Monasteries were built'],['فُصل المقدس عن الدنيوي','تأسست الجامعات','تُرجم أرسطو','بُنيت الأديرة'],0,'A division begun by the Scholastics and widened by humanism.','فصل بدأه المدرسيون ووسّعته الإنسانية.')],
}
import random
for k,qs in QZ.items():
    for i,qq in enumerate(qs):
        r=random.Random(k+str(i)); n=len(qq['o']['en']); perm=list(range(n)); r.shuffle(perm)
        qq['o']={'en':[qq['o']['en'][j] for j in perm],'ar':[qq['o']['ar'][j] for j in perm]}; qq['a']=perm.index(qq['a'])
sections=[]
for i,(id_,g,m,te,ta,se,sa,lec) in enumerate(M):
    en,ar=sp(id_)
    words=len(re.sub('<[^>]+>',' ',en).split())
    sections.append({'id':id_,'g':g,'n':str(i+1),'m':m,'t':b(te,ta),'s':b(se,sa),'lec':lec,'min':max(3,round(words/200)),'html':b(en,ar),'quiz':QZ[id_]})
def q(we,wa,qe,qa,src,k,l): return {'w':b(we,wa),'q':b(qe,qa),'src':src,'k':k,'l':l}
quotes=[
 q('Thales','طاليس','All things are full of gods.','كل الأشياء مملوءة بالآلهة.','Aristotle, De Anima 411a8 (DK 11 A22)','pre','milesians'),
 q('Anaximander','أنكسيمندر','The boundless (apeiron) is the beginning of all things … they pay penalty and retribution to each other for their injustice according to the ordering of time.','اللامحدود (الأبيرون) أصل كل الأشياء... وهي تدفع بعضها لبعض العقوبة والجزاء عن ظلمها بحسب ترتيب الزمان.','DK 12 B1','pre','milesians'),
 q('Xenophanes','أكسينوفان','If oxen and horses and lions had hands … horses would draw the forms of gods like horses, and oxen like oxen.','لو كان للثيران والخيل والأسود أيدٍ... لرسمت الخيلُ الآلهةَ على هيئة خيل، والثيرانُ على هيئة ثيران.','DK 21 B15','pre','pythagoras'),
 q('Xenophanes','أكسينوفان','One god, greatest among gods and men, in no way like mortals in body or in thought.','إله واحد، أعظم الآلهة والبشر، لا يشبه الفانين في جسد ولا في فكر.','DK 21 B23','pre','pythagoras'),
 q('Heraclitus','هيراقليطس','You cannot step twice into the same river.','لا يمكنك أن تنزل النهر نفسه مرتين.','DK 22 B91 (cf. B12)','pre','heraclitus'),
 q('Heraclitus','هيراقليطس','Listening not to me but to the Logos, it is wise to agree that all things are one.','إن أصغيتم لا إليّ بل إلى اللوجوس، فمن الحكمة أن تقرّوا بأن كل الأشياء واحد.','DK 22 B50','pre','heraclitus'),
 q('Heraclitus','هيراقليطس','Character is a person’s destiny (ēthos anthrōpō daimōn).','طبع الإنسان قدره.','DK 22 B119','pre','heraclitus'),
 q('Parmenides','بارمنيدس','It is, and it is impossible for it not to be.','إنه موجود، ومن المستحيل ألّا يكون.','DK 28 B2','pre','heraclitus'),
 q('Protagoras','بروتاغوراس','Man is the measure of all things: of things that are, that they are, and of things that are not, that they are not.','الإنسان مقياس كل شيء: الموجود أنه موجود، وغير الموجود أنه غير موجود.','DK 80 B1','pre','pluralists'),
 q('Democritus','ديمقريطس','By convention sweet, by convention bitter … in reality atoms and void.','بالعُرف حلو، وبالعُرف مُرّ... وفي الحقيقة ذرات وخلاء.','DK 68 B9','pre','pluralists'),
 q('Socrates','سقراط','I do not think I know what I do not know.','لا أظن أنني أعرف ما لا أعرفه.','Plato, Apology 21d','soc','socrates'),
 q('Socrates','سقراط','The unexamined life is not worth living for a human being.','الحياة التي لا تُفحص لا تستحق أن يحياها الإنسان.','Plato, Apology 38a','soc','socrates'),
 q('Socrates','سقراط','No evil can happen to a good man, either in life or after death.','لا يمكن أن يصيب الإنسانَ الصالح شرٌّ، لا في الحياة ولا بعد الموت.','Plato, Apology 41d','soc','socrates'),
 q('Plato','أفلاطون','What is that which always is and has no becoming, and what is that which is always becoming and never is?','ما الذي يوجد دائمًا ولا صيرورة له، وما الذي يصير دائمًا ولا يوجد أبدًا؟','Timaeus 27d','pla','plato-meta'),
 q('Plato','أفلاطون','Philosophy begins in wonder.','الفلسفة تبدأ بالدهشة.','Theaetetus 155d','pla','plato-know'),
 q('Plato','أفلاطون','We should try to flee from here to there as quickly as we can; and to flee is to become like God as far as possible.','ينبغي أن نسعى إلى الهرب من هنا إلى هناك بأسرع ما يمكن؛ والهرب هو التشبّه بالله قدر الإمكان.','Theaetetus 176a–b','pla','plato-soul'),
 q('Aristotle','أرسطو','All human beings by nature desire to know.','كل البشر يشتهون المعرفة بالطبع.','Metaphysics 1.1, 980a','ari','aristotle'),
 q('Aristotle','أرسطو','The soul is the first actuality of a natural body that has life potentially.','النفس هي الكمال الأول لجسم طبيعي ذي حياة بالقوة.','De Anima 2.1, 412a','ari','aristotle'),
 q('Aristotle','أرسطو','One swallow does not make a spring, nor does one day; so one day or a short time does not make a person blessed and happy.','سنونو واحد لا يصنع ربيعًا، ولا يوم واحد؛ وكذلك يوم واحد أو وقت قصير لا يجعل الإنسان مغبوطًا سعيدًا.','Nicomachean Ethics 1.7, 1098a','ari','aristotle'),
 q('Aristotle','أرسطو','Wisdom produces happiness: being a part of the whole of virtue, it makes one happy by being possessed and by being active.','الحكمة تُنتج السعادة: فلكونها جزءًا من الفضيلة كلها، تجعل الإنسان سعيدًا بامتلاكها وممارستها.','Nicomachean Ethics 6.12, 1144a','ari','medieval'),
 q('Diogenes','ديوجين','I am a citizen of the world (kosmopolitēs).','أنا مواطن العالم.','Diogenes Laertius 6.63','hel','hellenistic'),
 q('Epicurus','أبيقور','Death is nothing to us: when we are, death is not; when death is, we are not.','الموت لا شيء بالنسبة إلينا: حين نكون لا يكون الموت، وحين يكون الموت لا نكون.','Letter to Menoeceus 125','hel','hellenistic'),
 q('Epictetus','إبكتيتوس','Some things are up to us and some are not.','بعض الأشياء في مقدورنا وبعضها ليس في مقدورنا.','Enchiridion 1','sto','stoics'),
 q('Epictetus','إبكتيتوس','People are disturbed not by things, but by their judgements about things.','لا تُزعج الناسَ الأشياءُ، بل أحكامهم على الأشياء.','Enchiridion 5','sto','stoics'),
 q('Seneca','سينيكا','God is near you, he is with you, he is within you.','الله قريب منك، إنه معك، إنه في داخلك.','Letters 41.1','sto','stoics'),
 q('Marcus Aurelius','ماركوس أوريليوس','The universe is change; life is opinion.','الكون تغيّر؛ والحياة رأي.','Meditations 4.3','sto','stoics'),
 q('St. Paul','القديس بولس','In him we live and move and have our being; as even some of your own poets have said, “For we are also his offspring.”','لأننا به نحيا ونتحرك ونوجد، كما قال بعض شعرائكم أيضًا: «لأننا أيضًا ذريته».','Acts 17:28','fat','stoics'),
 q('Justin Martyr','يوستينوس الشهيد','Whatever things were rightly said among all men are the property of us Christians.','كل ما قيل حسنًا عند كل الناس هو ملك لنا نحن المسيحيين.','Second Apology 13','fat','socrates'),
 q('Justin Martyr','يوستينوس الشهيد','Those who lived with the Logos are Christians, even though they were thought atheists; such as, among the Greeks, Socrates and Heraclitus.','الذين عاشوا مع اللوجوس مسيحيون، وإن حُسبوا ملحدين؛ مثل سقراط وهيراقليطس عند اليونانيين.','First Apology 46','fat','heraclitus'),
 q('Clement of Alexandria','كليمندس السكندري','Philosophy was a schoolmaster to bring the Greek mind to Christ, as the Law brought the Hebrews.','كانت الفلسفة مؤدِّبًا يقود الفكر اليوناني إلى المسيح، كما قاد الناموسُ العبرانيين.','Stromata 1.5','fat','clement'),
 q('Tertullian','ترتليان','What has Athens to do with Jerusalem?','ما لأثينا وأورشليم؟','Prescription against Heretics 7','fat','intro'),
 q('Plotinus','أفلوطين','The flight of the alone to the Alone.','هروب الوحيد إلى الوحيد.','Enneads 6.9.11','neo','plotinus'),
 q('Plotinus','أفلوطين','Never stop sculpting your own statue.','لا تتوقف عن نحت تمثالك.','Enneads 1.6.9','neo','plotinus'),
 q('Origen','أوريجانوس','We might speak of philosophy itself as being ancillary to Christianity.','يمكننا أن نقول إن الفلسفة نفسها خادمة للمسيحية.','Letter to Gregory 1','fat','origen'),
 q('Origen','أوريجانوس','What is most necessary for understanding divine things is prayer.','أكثر ما يلزم لفهم الإلهيات هو الصلاة.','Letter to Gregory 3','fat','origen'),
 q('Rumi','الرومي','Try and be a sheet of paper with nothing on it. Be a spot of ground where nothing is growing, where something might be planted, a seed, possibly from the Absolute.','حاول أن تكون ورقة لا شيء عليها. كن بقعة أرض لا ينبت فيها شيء، حيث يمكن أن يُزرع شيء، بذرة، ربما من المطلق.','The Essential Rumi (trans. Barks), p. 15','med','islamic'),
 q('Isaac the Syrian','مار إسحق السرياني','He who is drunk and is ablaze does not know trouble, nor the world nor anything in it.','من سكر واشتعل لا يعرف ضيقًا، ولا العالم ولا ما فيه.','Mystic Treatises 6','fat','islamic'),
 q('Thomas Aquinas','توما الأكويني','Since both kinds of truth are from God, God would be the author of error, a thing which is impossible.','بما أن كلا النوعين من الحق من الله، لكان الله صانع الضلال، وهذا مستحيل.','Commentary on Boethius’ De Trinitate 2.3','med','medieval'),
 q('Augustine','أغسطينوس','If I am deceived, I am.','إن كنت مخدوعًا فأنا موجود.','City of God 11.26','med','medieval'),
 q('Augustine','أغسطينوس','Where I found truth, there I found God, who is Truth itself.','حيث وجدتُ الحق، هناك وجدتُ الله، الحق ذاته.','Confessions 10.24','med','medieval'),
 q('Isaac of Nineveh','مار إسحق النينوي','Wisdom is God.','الحكمة هي الله.','Mystic Treatises 35','fat','medieval'),
]
def g_(te,ta,gr,de,da,l): return {'t':b(te,ta),'gr':gr,'d':b(de,da),'l':l}
gloss=[
 g_('Archē','الأرخي (الأصل)','ἀρχή','Beginning, first principle: what everything comes from.','البداية، المبدأ الأول: ما يأتي منه كل شيء.','milesians'),
 g_('Apeiron','الأبيرون (اللامحدود)','ἄπειρον','The boundless, Anaximander’s first principle.','اللامحدود، مبدأ أنكسيمندر الأول.','milesians'),
 g_('Kosmos','الكوزموس','κόσμος','Order, beautiful arrangement; the ordered universe.','النظام والترتيب الجميل؛ الكون المنظَّم.','pythagoras'),
 g_('Logos','اللوجوس','λόγος','Word, reason, account; the rational order of the world (Heraclitus, Stoics) and the Word made flesh (John 1).','الكلمة والعقل والتعليل؛ نظام العالم العاقل (هيراقليطس والرواقيون) والكلمة المتجسد (يو ١).','heraclitus'),
 g_('Nous','النوس (العقل)','νοῦς','Mind, intellect; for Anaxagoras the orderer of the cosmos, for Plotinus the second hypostasis.','العقل؛ عند أنكساغوراس منظّم الكون، وعند أفلوطين الأقنوم الثاني.','pluralists'),
 g_('Aretē','الأريتي (الفضيلة)','ἀρετή','Excellence, virtue: a thing doing its work well.','الامتياز والفضيلة: أن يؤدي الشيء عمله جيدًا.','socrates'),
 g_('Eudaimonia','الأودايمونيا (السعادة)','εὐδαιμονία','Flourishing, happiness: the goal of the good life.','الازدهار والسعادة: غاية الحياة الصالحة.','aristotle'),
 g_('Elenchus','الإلنخوس (التفنيد)','ἔλεγχος','Socratic cross-examination that tests a claim by questions.','الفحص السقراطي الذي يمتحن القول بالأسئلة.','socrates'),
 g_('Aporia','الأبوريا (الحيرة)','ἀπορία','Perplexity, “no way through”: the fruitful confusion before learning.','الحيرة، «لا مخرج»: الارتباك المثمر قبل التعلّم.','plato-know'),
 g_('Anamnēsis','الأنامنيسيس (التذكّر)','ἀνάμνησις','Recollection: Plato’s view that learning is remembering.','التذكّر: رأي أفلاطون أن التعلّم استرجاع.','plato-know'),
 g_('Epistēmē','الإبستيمي (العلم)','ἐπιστήμη','Knowledge in the strict sense, grounded and stable.','المعرفة بالمعنى الدقيق، المؤسَّسة والثابتة.','plato-know'),
 g_('Doxa','الدوكسا (الظن)','δόξα','Opinion, belief about the changing world.','الظن أو الرأي في العالم المتغيّر.','plato-know'),
 g_('Eidos / Idea','الإيدوس (المثال)','εἶδος / ἰδέα','Form: the eternal pattern of a thing, grasped by the mind.','الصورة أو المثال: النموذج الأزلي للشيء، يدركه العقل.','plato-meta'),
 g_('Eikōn','الإيكون (الصورة)','εἰκών','Image, likeness: the cosmos as an icon of its eternal model.','الصورة أو الشبه: الكون أيقونة لنموذجه الأزلي.','plato-meta'),
 g_('Dēmiourgos','الديميورغوس (الصانع)','δημιουργός','The divine Craftsman of the Timaeus who shapes the world.','الصانع الإلهي في «طيماوس» الذي يشكّل العالم.','plato-meta'),
 g_('Psychē','البسيخي (النفس)','ψυχή','Soul: the principle of life.','النفس: مبدأ الحياة.','plato-soul'),
 g_('Thymos','الثيموس (الغضب)','θυμός','Spirit, the “spirited” part of the soul: anger, courage, honour.','الجزء الغضبي من النفس: الغضب والشجاعة والكرامة.','plato-soul'),
 g_('Hylē and morphē','الهيولى والصورة','ὕλη / μορφή','Matter and form: Aristotle’s analysis of every substance.','المادة والصورة: تحليل أرسطو لكل جوهر.','aristotle'),
 g_('Telos','التيلوس (الغاية)','τέλος','End, goal, purpose: the final cause.','الغاية والهدف: العلة الغائية.','aristotle'),
 g_('Entelecheia','الإنتليخيا (الكمال)','ἐντελέχεια','Actuality, having reached its end; the soul as first actuality of the body.','الفعل وبلوغ الغاية؛ النفس كمال أول للجسد.','aristotle'),
 g_('Autarkeia','الأوتاركيا (الاكتفاء)','αὐτάρκεια','Self-sufficiency, the Cynic and Stoic ideal.','الاكتفاء الذاتي، مثال الكلبيين والرواقيين.','hellenistic'),
 g_('Ataraxia','الأتاراكسيا (الطمأنينة)','ἀταραξία','Freedom from disturbance, the Epicurean and Sceptic goal.','التحرر من الاضطراب، غاية الأبيقوريين والشكاك.','hellenistic'),
 g_('Epochē','الإيبوخي (تعليق الحكم)','ἐποχή','Suspension of judgement, the Sceptic practice.','تعليق الحكم، ممارسة الشكاك.','hellenistic'),
 g_('Adiaphora','الأديافورا (غير الفارق)','ἀδιάφορα','“Indifferents”: health, wealth and the like, neither good nor bad for the Stoics.','«الأمور غير الفارقة»: الصحة والغنى ونحوهما، ليست خيرًا ولا شرًا عند الرواقيين.','stoics'),
 g_('Eph’ hēmin','إف هيمين (في مقدورنا)','ἐφ’ ἡμῖν','“Up to us”: our judgements and choices (Epictetus).','«في مقدورنا»: أحكامنا واختياراتنا (إبكتيتوس).','stoics'),
 g_('Hēgemonikon','الهيغيمونيكون (القوة القائدة)','ἡγεμονικόν','The ruling faculty of the soul, reason.','القوة القائدة في النفس، أي العقل.','stoics'),
 g_('Apatheia','الأباثيا (عدم الانفعال)','ἀπάθεια','Freedom from destructive passions; later a Christian ascetic ideal.','التحرر من الأهواء المدمِّرة؛ صارت لاحقًا مثالًا نسكيًا مسيحيًا.','stoics'),
 g_('Logos spermatikos','اللوجوس سبيرماتيكوس (الكلمة البذرية)','λόγος σπερματικός','The “seed-bearing Word”; for Justin, seeds of truth in all peoples.','«الكلمة البذرية»؛ عند يوستينوس بذور الحق في كل الشعوب.','stoics'),
 g_('Askēsis','الأسكيسيس (النسك)','ἄσκησις','Training, exercise; the discipline of the soul.','التدريب والرياضة؛ انضباط النفس.','plato-know'),
 g_('Gnōsis','الغنوسيس (المعرفة)','γνῶσις','Knowledge, for Clement the loving knowledge of God of the mature Christian.','المعرفة، وهي عند كليمندس معرفة الله المُحبّة للمسيحي الناضج.','clement'),
 g_('Homoiōsis theō','التشبّه بالله','ὁμοίωσις θεῷ','Likeness to God, the goal of life for Plato, Plotinus and the Fathers.','التشبّه بالله، غاية الحياة عند أفلاطون وأفلوطين والآباء.','clement'),
 g_('Hypostasis','الهيبوستاسيس (الأقنوم)','ὑπόστασις','Underlying reality; Plotinus’ three principles; later the Persons of the Trinity.','الحقيقة القائمة؛ مبادئ أفلوطين الثلاثة؛ ولاحقًا أقانيم الثالوث.','plotinus'),
 g_('Apophatic','الأبوفاتي (السلبي)','ἀπόφασις','Speaking of God by negation, since God is beyond all concepts.','الكلام عن الله بالنفي لأنه فوق كل المفاهيم.','plotinus'),
 g_('Theōsis','الثيوسيس (التأله)','θέωσις','Deification, union with God by grace.','التأله، الاتحاد بالله بالنعمة.','islamic'),
 g_('Falsafa','الفلسفة (فلسفة)','فلسفة','Arabic philosophy in the Greek tradition; its practitioners are the falāsifa.','الفلسفة بالعربية في التقليد اليوناني؛ وأصحابها الفلاسفة.','islamic'),
 g_('Kalām','الكلام','كلام','Rational theology of the mutakallimūn (Mu‘tazilites, Ash‘arites).','اللاهوت العقلي عند المتكلمين (المعتزلة والأشاعرة).','islamic'),
 g_('Taqlīd','التقليد','تقليد','Accepting knowledge on the authority of others.','قبول المعرفة بسلطة الآخرين.','islamic'),
]
compare={'head':{'en':['Question','Presocratics','Plato','Aristotle','Epicureans','Stoics','Plotinus'],'ar':['السؤال','ما قبل سقراط','أفلاطون','أرسطو','الأبيقوريون','الرواقيون','أفلوطين']},
'rows':[
 {'en':['What is ultimately real?','One stuff (water, air, apeiron), or flux, or Being, or atoms','The eternal Forms; the world is their image','Individual substances: matter + form','Atoms and the void','One living, rational body pervaded by Logos','The One, beyond being'],
  'ar':['ما الحقيقي في النهاية؟','مادة واحدة (ماء، هواء، أبيرون)، أو تغيّر، أو وجود، أو ذرات','المُثُل الأزلية؛ والعالم صورتها','الجواهر الفردية: مادة + صورة','الذرات والخلاء','جسد واحد حيّ عاقل يسري فيه اللوجوس','الواحد، فوق الوجود']},
 {'en':['What is the soul?','Air, fire, number, or atoms; immortal for Pythagoras','Immortal, tripartite, prisoner of the body','The form of a living body','A body of fine atoms that dissolves at death','Fiery breath; its ruling part is reason','A descent from the World Soul that must return'],
  'ar':['ما النفس؟','هواء أو نار أو عدد أو ذرات؛ خالدة عند فيثاغورس','خالدة، ثلاثية، سجينة الجسد','صورة الجسد الحي','جسم من ذرات لطيفة يتحلل بالموت','نَفَس ناري؛ جزؤه القائد هو العقل','نازلة من النفس الكلية وعليها أن تعود']},
 {'en':['How do we know?','By reason beyond the senses (Parmenides) or by observing nature','Recollection; dialectic rises to the Forms','From the senses, by abstraction and logic','Through the senses, which never lie','By assent to clear impressions','By turning inward and ascending to union'],
  'ar':['كيف نعرف؟','بالعقل فوق الحواس (بارمنيدس) أو بملاحظة الطبيعة','بالتذكّر؛ والجدل يصعد إلى المُثُل','من الحواس بالتجريد والمنطق','بالحواس التي لا تكذب','بالتصديق على الانطباعات الواضحة','بالرجوع إلى الداخل والصعود إلى الاتحاد']},
 {'en':['What is the good life?','Harmony with the cosmos (Pythagorean way of life)','Justice in the soul; becoming like God','Eudaimonia: virtuous activity of reason, with friends and goods','Ataraxia: simple pleasures, friendship','Virtue alone; live according to nature','Purification and likeness to God'],
  'ar':['ما الحياة الصالحة؟','التناغم مع الكون (نمط الحياة الفيثاغوري)','العدل في النفس؛ التشبّه بالله','الأودايمونيا: نشاط العقل الفاضل مع الأصدقاء والخيرات','الأتاراكسيا: لذات بسيطة وصداقة','الفضيلة وحدها؛ العيش وفق الطبيعة','التطهّر والتشبّه بالله']},
 {'en':['God or the divine','“Full of gods”; Xenophanes’ one God','The Good; the Craftsman','The Unmoved Mover, thought thinking itself','Gods exist but do not care for us','God = Logos = Nature = Providence','The One, from which all emanates'],
  'ar':['الله أو الإلهي','«مملوءة بالآلهة»؛ الإله الواحد عند أكسينوفان','الخير؛ الصانع','المحرّك الذي لا يتحرك، الفكر الذي يفكّر في ذاته','الآلهة موجودة لكنها لا تبالي بنا','الله = اللوجوس = الطبيعة = العناية','الواحد الذي يفيض منه كل شيء']},
 {'en':['How the Fathers used it','Heraclitus’ Logos as seed of truth (Justin)','Much admired; corrected on creation and the soul','Logic and categories; later central for Aquinas','Mostly rejected','Ethics and language adopted; fate and pantheism rejected','Apophatic language and the ascent of the soul'],
  'ar':['كيف استخدمها الآباء','لوجوس هيراقليطس بذرة حق (يوستينوس)','موضع إعجاب؛ مع تصحيح في الخلق والنفس','المنطق والمقولات؛ ولاحقًا مركزي عند الأكويني','رُفضت غالبًا','تبنّوا الأخلاق واللغة؛ ورفضوا القدر ووحدة الوجود','لغة النفي وصعود النفس']},
]}
def t(ne,na,b_,d,k,l=None,u=False,xe='',xa=''): return {'n':b(ne,na),'b':b_,'d':d,'u':u,'k':k,'l':l,'x':b(xe or ne,xa or na)}
tl=[
 t('Thales','طاليس',-624,-546,'pre','milesians',False,'First Greek philosopher; explained eclipses','أول فيلسوف يوناني؛ فسّر الكسوف'),
 t('Anaximander','أنكسيمندر',-610,-546,'pre','milesians'),
 t('Pythagoras','فيثاغورس',-580,-500,'pre','pythagoras',False,'Mathematician','رياضي'),
 t('Xenophanes','أكسينوفان',-560,-478,'pre','pythagoras',True,'One God','الإله الواحد'),
 t('Buddha','بوذا',-560,-480,'oth',None,True),
 t('Confucius','كونفوشيوس',-551,-479,'oth'),
 t('Heraclitus','هيراقليطس',-535,-475,'pre','heraclitus',True),
 t('Parmenides','بارمنيدس',-515,-445,'pre','heraclitus',True),
 t('Anaxagoras','أنكساغوراس',-500,-428,'pre','pluralists',True),
 t('Empedocles','إمبيدوكليس',-490,-430,'pre','pluralists',True),
 t('Protagoras','بروتاغوراس',-490,-420,'pre','pluralists',True),
 t('Socrates','سقراط',-470,-399,'cla','socrates'),
 t('Democritus','ديمقريطس',-460,-370,'pre','pluralists',True,'First to propose atoms','أول من قال بالذرات'),
 t('Antisthenes','أنتيستينس',-445,-365,'hel','hellenistic',False,'Founder of Cynicism','مؤسس الكلبية'),
 t('Plato','أفلاطون',-428,-348,'cla','plato-meta'),
 t('Diogenes of Sinope','ديوجين السينوبي',-390,-320,'hel','hellenistic',True,'The archetypal Cynic','الكلبي النموذجي'),
 t('Aristotle','أرسطو',-384,-322,'cla','aristotle'),
 t('Pyrrho','بيرون',-360,-270,'hel','hellenistic',True,'Founder of Scepticism','مؤسس الشكّية'),
 t('Epicurus','أبيقور',-341,-270,'hel','hellenistic'),
 t('Zeno of Citium','زينون الكيتيومي',-334,-262,'hel','stoics',True,'Founder of Stoicism','مؤسس الرواقية'),
 t('Euclid','إقليدس',-300,-220,'oth',None,True,'Mathematician','رياضي'),
 t('Cicero','شيشرون',-106,-43,'rom',None,False,'Statesman; brought Greek philosophy into Latin','رجل دولة؛ نقل الفلسفة اليونانية إلى اللاتينية'),
 t('Philo of Alexandria','فيلون السكندري',-25,50,'oth',None,True,'Jewish philosopher','فيلسوف يهودي'),
 t('Seneca','سينيكا',-4,65,'rom','stoics',True),
 t('Epictetus','إبكتيتوس',50,135,'rom','stoics',True),
 t('Plutarch','بلوتارخ',46,119,'rom'),
 t('Justin Martyr','يوستينوس الشهيد',100,165,'chr','socrates'),
 t('Marcus Aurelius','ماركوس أوريليوس',121,180,'rom','stoics'),
 t('Clement of Alexandria','كليمندس السكندري',150,211,'chr','clement',True),
 t('Tertullian','ترتليان',155,220,'chr','intro'),
 t('Origen','أوريجانوس',185,254,'chr','origen',True),
 t('Plotinus','أفلوطين',204,270,'rom','plotinus'),
 t('Athanasius of Alexandria','أثناسيوس الرسولي',293,373,'chr'),
 t('Basil of Caesarea','باسيليوس الكبير',329,379,'chr','intro'),
 t('Gregory of Nyssa','غريغوريوس النيسي',335,394,'chr','plato-soul'),
 t('Augustine of Hippo','أغسطينوس',354,430,'chr','medieval'),
 t('Cyril of Alexandria','كيرلس السكندري',374,444,'chr'),
]
tlnote=b('<div class="note" style="margin-top:14px"><p>The course chart goes on into the Middle Ages: Boethius (c. 480–524), al-Kindi (c. 801–873), al-Farabi (c. 872–951), Avicenna (c. 980–1037), al-Ghazali (c. 1058–1111), Averroes (1126–1198), Maimonides (c. 1135–1204), Rumi (1207–1273) and Thomas Aquinas (c. 1224–1274). See <a href="#islamic">Lesson 16</a> and <a href="#medieval">Lesson 17</a>.</p></div>',
 '<div class="note" style="margin-top:14px"><p>يمتد جدول المادة إلى العصور الوسطى: بوئثيوس (نحو ٤٨٠–٥٢٤)، الكندي (نحو ٨٠١–٨٧٣)، الفارابي (نحو ٨٧٢–٩٥١)، ابن سينا (نحو ٩٨٠–١٠٣٧)، الغزالي (نحو ١٠٥٨–١١١١)، ابن رشد (١١٢٦–١١٩٨)، ابن ميمون (نحو ١١٣٥–١٢٠٤)، الرومي (١٢٠٧–١٢٧٣)، توما الأكويني (نحو ١٢٢٤–١٢٧٤). انظر <a href="#islamic">الدرس ١٦</a> و<a href="#medieval">الدرس ١٧</a>.</p></div>')
def pages(f):
    try:
        o=subprocess.run(['pdfinfo',f],capture_output=True,text=True).stdout
        return int(re.search(r'Pages:\s+(\d+)',o).group(1))
    except Exception: return None
def size(f):
    s=os.path.getsize(f); return ('%.1f MB'%(s/1048576)) if s>=1048576 else ('%d KB'%round(s/1024))
def L_(slug,c,te,ta,de,da,l):
    f='pdf/'+slug+('.docx' if slug.endswith('links') else '.pdf'); p=B+'/'+f
    cov='cov/'+slug+'.jpg'
    return {'f':f,'cov':cov if os.path.exists(B+'/'+cov) else None,'t':b(te,ta),'d':b(de,da),'c':c,'pg':pages(p) if f.endswith('.pdf') else None,'sz':size(p),'l':l}
lib=[
 L_('lec-1','lec','Lecture 1 · Introduction: Ancient and Medieval Philosophy for Servants','المحاضرة ١ · مقدمة: الفلسفة القديمة والوسيطة للخدام','Why study philosophy, its brief history, the great questions, and what the Fathers said about it.','لماذا ندرس الفلسفة، تاريخها الموجز، الأسئلة الكبرى، وما قاله الآباء عنها.','intro'),
 L_('lec-2-a','lec','Lecture 2 · Socrates','المحاضرة ٢ · سقراط','Wisdom, the Socratic method, the care of the soul, death, and the Fathers on Socrates.','الحكمة، المنهج السقراطي، العناية بالنفس، الموت، وموقف الآباء من سقراط.','socrates'),
 L_('lec-2-b','hand','Handout 2 · From Plato’s Apology','نصوص ٢ · من «دفاع سقراط» لأفلاطون','Primary passages from Socrates’ defence speech.','مقاطع أصلية من خطاب دفاع سقراط.','socrates'),
 L_('lec-2-c','hand','Handout 2 · Justin Martyr, Second Apology (ch. 10, 13)','نصوص ٢ · يوستينوس الشهيد، الدفاع الثاني (ف ١٠، ١٣)','Christ known in part by Socrates; the seeds of the Logos.','المسيح معروف جزئيًا لسقراط؛ بذور اللوجوس.','socrates'),
 L_('lec-3-a','lec','Lecture 3 · Plato’s Metaphysics','المحاضرة ٣ · ميتافيزيقا أفلاطون','Being and Becoming, the Craftsman, the Cave, icons, and the Fathers.','الوجود والصيرورة، الصانع، الكهف، الأيقونات، والآباء.','plato-meta'),
 L_('lec-3-b','hand','Handout 3 · Plato’s Metaphysics','نصوص ٣ · ميتافيزيقا أفلاطون','The Timaeus on Being, Becoming and images; the Cave.','«طيماوس» عن الوجود والصيرورة والصور؛ الكهف.','plato-meta'),
 L_('lec-4-a','lec','Lecture 4 · Plato’s Epistemology','المحاضرة ٤ · نظرية المعرفة عند أفلاطون','Knowledge and opinion, the Divided Line, aporia, recollection, the midwife.','المعرفة والظن، الخط المقسوم، الحيرة، التذكّر، القابلة.','plato-know'),
 L_('lec-4-b','hand','Handout 4 · Plato’s Epistemology','نصوص ٤ · نظرية المعرفة عند أفلاطون','Being and Becoming, knowing and opining: key passages.','الوجود والصيرورة، المعرفة والظن: نصوص رئيسية.','plato-know'),
 L_('lec-5-a','lec','Lecture 5 · Plato on the Soul','المحاضرة ٥ · أفلاطون والنفس','What the soul is, dualism, the tripartite soul, and the Fathers’ corrections.','ما النفس، الثنائية، النفس الثلاثية، وتصحيحات الآباء.','plato-soul'),
 L_('lec-5-b','hand','Handout 5 · Plato and the Soul','نصوص ٥ · أفلاطون والنفس','Phaedo, Republic and Phaedrus on the soul.','«فيدون» و«الجمهورية» و«فايدروس» عن النفس.','plato-soul'),
 L_('lec-6-a','lec','Lecture 6 · Aristotle','المحاضرة ٦ · أرسطو','Who Aristotle was; soul, hylomorphism, the four causes, legacy.','من هو أرسطو؛ النفس، الهيلومورفية، العلل الأربع، الإرث.','aristotle'),
 L_('lec-6-b','hand','Handout 6 · Aristotle','نصوص ٦ · أرسطو','Passages from De Anima.','مقاطع من «في النفس».','aristotle'),
 L_('lec-7-a','lec','Lecture 7 · Stoicism','المحاضرة ٧ · الرواقية','Virtue and indifferents, reason and will, God and fate, Paul and the Stoics.','الفضيلة وغير الفارق، العقل والإرادة، الله والقدر، بولس والرواقيون.','stoics'),
 L_('lec-7-b','hand','Handout 7 · The Stoics','نصوص ٧ · الرواقيون','Long & Sedley selections, Epictetus and Seneca.','مختارات لونغ وسيدلي، إبكتيتوس وسينيكا.','stoics'),
 L_('lec-8-a','lec','Lecture 8 · Clement of Alexandria','المحاضرة ٨ · كليمندس السكندري','Christianity as the true philosophy; faith and knowledge; the soul and the good life.','المسيحية الفلسفة الحقيقية؛ الإيمان والمعرفة؛ النفس والحياة الصالحة.','clement'),
 L_('lec-8-b','hand','Handout 8 · Clement','نصوص ٨ · كليمندس','Scholarly and primary passages on Clement.','نصوص أصلية ودراسية عن كليمندس.','clement'),
 L_('lec-8-c','hand','Christianity and Philosophy: Some Primary Sources','المسيحية والفلسفة: نصوص أصلية','Origen, Against Celsus I.9 and other early Christian texts on philosophy.','أوريجانوس، ضد كلسوس ١: ٩ ونصوص مسيحية مبكرة أخرى عن الفلسفة.','clement'),
 L_('lec-8-d','hand','Clement of Alexandria · The Stromata (excerpts)','كليمندس السكندري · المتفرقات (مختارات)','“Philosophy the handmaid of theology” and other chapters.','«الفلسفة خادمة اللاهوت» وفصول أخرى.','clement'),
 L_('lec-8-e','art','Fr. Matthew Baker · “Faith Seeking Understanding” Part II: Clement of Alexandria','الأب ماثيو بيكر · «إيمان يطلب الفهم» الجزء الثاني: كليمندس السكندري','An article on Clement’s view of faith and reason (2014). The file “faith seeking understanding part 2” in the project is the same document.','مقال عن نظرة كليمندس للإيمان والعقل (٢٠١٤). ملف «faith seeking understanding part 2» في المشروع هو المستند نفسه.','clement'),
 L_('lec-9-a','lec','Lecture 9 · Plotinus','المحاضرة ٩ · أفلوطين','Neoplatonism, the One, Intellect and Soul, virtue and the ascent.','الأفلاطونية المحدثة، الواحد والعقل والنفس، الفضيلة والصعود.','plotinus'),
 L_('lec-9-b','hand','Handout 9 · Plotinus','نصوص ٩ · أفلوطين','Wildberg and passages from the Enneads.','ويلدبرغ ومقاطع من «التاسوعات».','plotinus'),
 L_('lec-10-a','lec','Lecture 10 · Origen','المحاضرة ١٠ · أوريجانوس','Humility, spoiling the Egyptians, Scripture first, Platonic language.','الاتضاع، سلب المصريين، الكتاب أولًا، اللغة الأفلاطونية.','origen'),
 L_('lec-10-b','hand','Handout 10 · Origen','نصوص ١٠ · أوريجانوس','On First Principles and the Letter to Gregory.','«في المبادئ» و«الرسالة إلى غريغوريوس».','origen'),
 L_('lec-11-a','lec','Lecture 11 · Medieval Philosophy in the Islamic World','المحاضرة ١١ · الفلسفة الوسيطة في العالم الإسلامي','Falsafa, kalam, taqlid, Sufism and Rumi.','الفلسفة، الكلام، التقليد، التصوف والرومي.','islamic'),
 L_('lec-12-a','lec','Lecture 12 · Medieval Philosophy in Europe','المحاضرة ١٢ · الفلسفة الوسيطة في أوروبا','Scholasticism, the universities, sacred and secular, East and West.','المدرسية، الجامعات، المقدس والدنيوي، الشرق والغرب.','medieval'),
 L_('lec-12-b','hand','Handout 12 · The Scholastics','نصوص ١٢ · المدرسيون','Aquinas on faith and reason, Richard of St Victor, Augustine and Aquinas on the soul.','الأكويني عن الإيمان والعقل، ريتشارد القديس فيكتور، أغسطينوس والأكويني عن النفس.','medieval'),
 L_('lec-12-c','hand','Thomas Aquinas · The Five Ways (Summa Theologica I q. 2)','توما الأكويني · الطرق الخمس (الخلاصة اللاهوتية ج١ س٢)','The full text of “Whether God exists?”.','النص الكامل لـ«هل الله موجود؟».','medieval'),
 L_('philisophers-timeline','ref','Philosophers’ timeline','الخط الزمني للفلاسفة','The course chart of philosophers and Church Fathers with birth and death dates.','جدول المادة للفلاسفة وآباء الكنيسة بتواريخ الميلاد والوفاة.',None),
 L_('article-study-theology','art','Ragnar Holte · Logos Spermatikos: Christianity and Ancient Philosophy according to St. Justin’s Apologies','راغنار هولته · اللوجوس البذري: المسيحية والفلسفة القديمة بحسب دفاعيات يوستينوس','Studia Theologica 12 (1958). A classic study of Justin’s “seed-bearing Logos”.','مجلة Studia Theologica ١٢ (١٩٥٨). دراسة كلاسيكية عن «اللوجوس البذري» عند يوستينوس.','stoics'),
 L_('article','art','Subrena E. Smith · Is Evolutionary Psychology Possible?','سوبرينا سميث · هل علم النفس التطوري ممكن؟','Biological Theory (2019). A modern philosophical critique of evolutionary psychology.','مجلة Biological Theory (٢٠١٩). نقد فلسفي حديث لعلم النفس التطوري.',None),
 L_('article-mind-matters','art','Mind Matters · “Philosopher flattens evolutionary psychology”','مقال Mind Matters · «فيلسوفة تهدم علم النفس التطوري»','A short news piece (2020) on Subrena Smith’s article.','خبر قصير (٢٠٢٠) عن مقال سوبرينا سميث.',None),
]
def lk(te,ta,*u): return {'t':b(te,ta),'u':[list(x) for x in u]}
links=[
 lk('Lecture 1 · Introduction','المحاضرة ١ · مقدمة',('https://www.tertullian.org/fathers/basil_litterature01.htm',b('St. Basil, Address to Young Men on Greek Literature','القديس باسيليوس، إلى الشباب عن الأدب اليوناني')),('https://pages.ucsd.edu/~dkjordan/arch/egypt/Petrie/EgyEloquent.html',b('The Eloquent Peasant (ancient Egypt)','الفلاح الفصيح (مصر القديمة)'))),
 lk('Lecture 2 · Socrates','المحاضرة ٢ · سقراط',('http://classics.mit.edu/Plato/apology.html',b('Plato, Apology (full text)','أفلاطون، الدفاع (النص الكامل)'))),
 lk('Lecture 3 · Plato’s metaphysics','المحاضرة ٣ · ميتافيزيقا أفلاطون',('https://www.newadvent.org/fathers/02105.htm',b('Clement, Stromata book 5','كليمندس، المتفرقات ٥')),('https://plato.stanford.edu/archives/spr2020/entries/metaphysics/',b('Stanford Encyclopedia: Metaphysics','موسوعة ستانفورد: الميتافيزيقا'))),
 lk('Lecture 4 · Plato’s epistemology','المحاضرة ٤ · المعرفة عند أفلاطون',('https://www.platonicfoundation.org/platos-alcibiades-1/',b('Plato, Alcibiades I','أفلاطون، ألكيبياديس الأول')),('https://www.platonicfoundation.org/meno/',b('Plato, Meno','أفلاطون، مينون'))),
 lk('Lecture 5 · Plato on the soul','المحاضرة ٥ · أفلاطون والنفس',('https://philosophycourse.info/platosite/3schart.html',b('Chart of the three parts of the soul','جدول أجزاء النفس الثلاثة'))),
 lk('Lecture 6 · Aristotle','المحاضرة ٦ · أرسطو',('https://psychclassics.yorku.ca/Aristotle/De-anima/index.htm',b('Aristotle, De Anima','أرسطو، في النفس')),('https://faculty.washington.edu/smcohen/520/Cats1-5.pdf',b('Aristotle, Categories 1–5','أرسطو، المقولات ١–٥'))),
 lk('Lecture 7 · Stoicism','المحاضرة ٧ · الرواقية',('https://en.wikipedia.org/wiki/Glossary_of_Stoicism_terms',b('Glossary of Stoic terms','معجم المصطلحات الرواقية')),('https://plato.stanford.edu/archives/spr2019/entries/stoicism/',b('Stanford Encyclopedia: Stoicism','موسوعة ستانفورد: الرواقية')),('https://www.sacred-texts.com/cla/dep/index.htm',b('Epictetus, Discourses','إبكتيتوس، المحادثات'))),
 lk('Lecture 8 · Clement','المحاضرة ٨ · كليمندس',('https://www.newadvent.org/fathers/02102.htm',b('Clement, Stromata book 1','كليمندس، المتفرقات ١')),('http://www.earlychristianwritings.com/text/aristides-kay.html',b('The Apology of Aristides','دفاع أريستيدس'))),
 lk('Lecture 9 · Plotinus','المحاضرة ٩ · أفلوطين',('http://www.earlychristianwritings.com/text/aristides-kay.html',b('The Apology of Aristides','دفاع أريستيدس')),('https://biblehub.com/library/plotinus/the_six_enneads/eighth_tractate_on_the_nature.htm',b('Plotinus, Enneads: on the nature of good and evil','أفلوطين، التاسوعات: في طبيعة الخير والشر'))),
 lk('Lecture 10 · Origen','المحاضرة ١٠ · أوريجانوس',('http://www.archangelmichaelchurch.net/Books_Newsletter/Fr%20Tadros%20Malaty_English/EB_TM_ORIGEN.pdf',b('Fr. Tadros Malaty, Origen (book)','القمص تادرس يعقوب ملطي، أوريجانوس (كتاب)')),('https://www.newadvent.org/cathen/11306b.htm',b('Catholic Encyclopedia: Origen and Origenism','الموسوعة الكاثوليكية: أوريجانوس والأوريجانية'))),
 lk('Lecture 11 · Islamic world','المحاضرة ١١ · العالم الإسلامي',('https://historyofphilosophy.net/contemporary-islam-von-kugelgen',b('Podcast: philosophy in the Islamic world in the last century','بودكاست: الفلسفة في العالم الإسلامي في القرن الأخير')),('https://stepfeed.com/6-contemporary-arab-philosophers-you-should-know-about-7521',b('Six contemporary Arab philosophers','ستة فلاسفة عرب معاصرين')),('https://aeon.co/ideas/when-philosophy-needed-muslims-jews-and-christians-alike',b('Adamson, “When philosophy needed Muslims, Jews and Christians alike”','آدمسون، «حين احتاجت الفلسفة المسلمين واليهود والمسيحيين معًا»'))),
 lk('Lecture 12 · Medieval Europe','المحاضرة ١٢ · أوروبا الوسيطة',('https://gratefultothedead.com/2013/09/05/how-theology-became-the-queen-of-the-sciences-and-how-aristotle-helped-us-see-that-all-truth-is-gods-truth/',b('How theology became the queen of the sciences','كيف صار اللاهوت ملكة العلوم')),('https://www.newadvent.org/summa/1002.htm#article3',b('Aquinas, Summa I q. 2 a. 3: the Five Ways','الأكويني، الخلاصة ج١ س٢ م٣: الطرق الخمس'))),
 lk('General','عام',('https://www.newadvent.org/fathers/310227.htm',b('St. Gregory of Nyssa, On the Soul and the Resurrection','القديس غريغوريوس النيسي، في النفس والقيامة')),('https://globaldigital.on.worldcat.org/oclc/1224042391',b('WorldCat record (course reading)','سجل WorldCat (قراءة المادة)')),('https://philosophyintrocourse.com/wp-content/uploads/2016/04/plato-ring-of-gyges.pdf',b('Plato, The Ring of Gyges','أفلاطون، خاتم جيجيس'))),
]
about=b('''<h1>About this study</h1><p>SOPHIA is a study guide built from the course <strong>“Ancient and Medieval Philosophy for Servants”</strong> (St. Paul’s Institute for Ministry Studies, Cairo): its 12 lectures, handouts, articles and timeline, all of which are in the <a href="#library">library</a>.</p><ul><li><b>Core path, Presocratics to the Stoics:</b> Lessons 1–12. The course itself begins with Socrates, so the Presocratics and the Cynics, Epicureans and Sceptics are added as <em>supplements</em>, built from the standard fragments (Diels–Kranz numbering, “DK”).</li><li><b>The heirs:</b> Lessons 13–17 follow the course’s later lectures on Clement, Plotinus, Origen, the Islamic world and medieval Europe.</li><li>Each lesson has key ideas, quotations with sources, diagrams, “lessons for today”, review questions and a short quiz. Your progress and quiz answers are saved in this browser.</li></ul><h2>How to use the controls</h2><ul><li><b>‹ ›</b> go back and forward between pages.</li><li><b>🌓</b> switches between automatic, night and day.</li><li><b>Aa Text</b> changes the font, size, line spacing and width, separately for English and Arabic.</li><li><b>عربي / English</b> switches the whole study between the two languages.</li><li>Search finds any word in every lesson, quotation, term and book.</li></ul><p class="note">Translations of ancient texts follow the course handouts where available; other fragments are given in standard English renderings. Arabic translations are made for this study.</p>''',
'''<h1>عن هذه الدراسة</h1><p>«صوفيا» دليل دراسي مبني على مادة <strong>«الفلسفة القديمة والوسيطة للخدام»</strong> (معهد القديس بولس لدراسات الخدمة، القاهرة): محاضراتها الاثنتي عشرة ونصوصها ومقالاتها وخطها الزمني، وكلها موجودة في <a href="#library">المكتبة</a>.</p><ul><li><b>المسار الأساسي، من ما قبل سقراط إلى الرواقيين:</b> الدروس ١–١٢. تبدأ المادة نفسها بسقراط، لذلك أُضيف فلاسفة ما قبل سقراط والكلبيون والأبيقوريون والشكاك <em>كإضافات مكمِّلة</em>، مبنية على الشذرات المعتمدة (ترقيم ديلز–كرانتس «DK»).</li><li><b>الورثة:</b> الدروس ١٣–١٧ تتبع محاضرات المادة اللاحقة عن كليمندس وأفلوطين وأوريجانوس والعالم الإسلامي وأوروبا الوسيطة.</li><li>في كل درس أفكار رئيسية، واقتباسات بمصادرها، ورسوم توضيحية، و«دروس لخدمة اليوم»، وأسئلة للمراجعة، واختبار قصير. يُحفظ تقدّمك وإجاباتك في هذا المتصفح.</li></ul><h2>استخدام أزرار التحكم</h2><ul><li><b>‹ ›</b> للرجوع والتقدّم بين الصفحات.</li><li><b>🌓</b> للتبديل بين الوضع التلقائي والليلي والنهاري.</li><li><b>Aa الخط</b> لتغيير نوع الخط وحجمه وتباعد الأسطر وعرضها، لكل من العربية والإنجليزية على حدة.</li><li><b>عربي / English</b> لتبديل الدراسة كلها بين اللغتين.</li><li>البحث يجد أي كلمة في كل الدروس والأقوال والمصطلحات والكتب.</li></ul><p class="note">ترجمات النصوص القديمة تتبع نصوص المادة حيث وُجدت، والشذرات الأخرى بترجمات إنجليزية معتمدة. أما الترجمة العربية فقد أُعدّت لهذه الدراسة.</p>''')
exec(open(SRC+'/extras.py',encoding='utf-8').read())
D={'cave':cave,'dlg':dlg,'council':council,'sections':sections,'groups':groups,'quotes':quotes,'gloss':gloss,'compare':compare,'tl':tl,'tlnote':tlnote,'lib':lib,'links':links,'about':about}
js=json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
shell=open(SRC+'/shell.html',encoding='utf-8').read()
assert shell.count('%%DATA%%')==1
open(B+'/index.html','w',encoding='utf-8').write(shell.replace('%%DATA%%',js))
print('ok',len(sections),len(quotes),len(gloss),len(tl),len(lib),os.path.getsize(B+'/index.html'))
for s in sections: print(s['id'],s['min'])
