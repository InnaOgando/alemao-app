# Days 4–17. Word: (word, art, kind, pt, en, pronPT, pronEN, ex, exPT, exEN, conj, ch, chEx, chConj)
D = {}

D[4] = dict(
 tip=("Verbos separáveis: aufstehen → Ich stehe … auf. O «auf» vai para o fim da frase.",
      "Some verbs split in two: aufstehen → Ich stehe … auf. The «auf» jumps to the end!"),
 words=[
  ("aufstehen","","verb","levantar-se","to get up","áuf-chtêen","OWF-shtay-en","Ich stehe um sieben Uhr auf.","Levanto-me às sete.","I get up at seven.",
   ["stehe auf","stehst auf","steht auf","stehen auf","steht auf","stehen auf"],"ufstah","Ich stah am sibni uf.",["stah uf","staasch uf","staht uf","stönd uf","stönd uf","stönd uf"]),
  ("duschen","","verb","tomar duche","to have a shower","dúchen","DOO-shen","Ich dusche am Morgen.","Tomo duche de manhã.","I shower in the morning.",
   ["dusche","duschst","duscht","duschen","duscht","duschen"],"dusche","Ich dusche am Morge.",None),
  ("anziehen","","verb","vestir(-se)","to put on, to get dressed","án-tsíen","AN-tsee-en","Ich ziehe mich an.","Visto-me.","I get dressed.",
   ["ziehe an","ziehst an","zieht an","ziehen an","zieht an","ziehen an"],"aalegge","Ich legg mi aa.",None),
 ],
 frases=[
  ("Guten Morgen!","Bom dia!","Good morning!","Guete Morge!"),
  ("Ich bin noch müde.","Ainda estou cansada.","I'm still tired.","Ich bi no müed."),
  ("Wie spät ist es?","Que horas são?","What time is it?","Wie spaat isch es?"),
  ("Ich stehe um sieben Uhr auf.","Levanto-me às sete.","I get up at seven.","Ich stah am sibni uf."),
  ("Ich putze mir die Zähne.","Lavo os dentes.","I brush my teeth.","Ich putz mer d Zää."),
  ("Beeil dich!","Despacha-te!","Hurry up!","Pressier!"),
 ],
 practice=[
  ("Ich stehe früh auf.","Levanto-me cedo.","I get up early.","aufstehen","stehe"),
  ("Wann stehst du auf?","A que horas te levantas?","When do you get up?","aufstehen","stehst"),
  ("Er duscht am Morgen.","Ele toma duche de manhã.","He showers in the morning.","duschen","duscht"),
  ("Wir duschen am Abend.","Tomamos duche à noite.","We shower in the evening.","duschen","duschen"),
  ("Ich ziehe mich schnell an.","Visto-me depressa.","I get dressed quickly.","anziehen","ziehe"),
 ],
 cards=[
  ("Am Morgen habe ich Hunger.","De manhã tenho fome.","In the morning I'm hungry."),
  ("Ich gehe jetzt ins Bad.","Vou agora à casa de banho.","I'm going to the bathroom now."),
  ("Bist du schon wach?","Já estás acordada?","Are you awake yet?"),
  ("Ich will noch schlafen.","Ainda quero dormir.","I want to sleep a bit more."),
 ],
 dialog=[
  ("Mama","Guten Morgen! Bist du wach?","Bom dia! Estás acordada?","Good morning! Are you awake?"),
  ("Mia","Nein, ich bin noch müde.","Não, ainda estou cansada.","No, I'm still tired."),
  ("Mama","Es ist sieben Uhr. Steh auf!","São sete horas. Levanta-te!","It's seven o'clock. Get up!"),
  ("Mia","Okay, ich dusche jetzt.","Está bem, vou tomar duche agora.","OK, I'll have a shower now."),
 ],
)

D[5] = dict(
 tip=("«Ich möchte…» = queria… (forma educada). É a frase mais útil no café e nas lojas.",
      "«Ich möchte…» = I would like… It's the polite way to ask for things."),
 words=[
  ("essen","","verb","comer","to eat","éssen","ESS-en","Ich esse einen Apfel.","Como uma maçã.","I'm eating an apple.",
   ["esse","isst","isst","essen","esst","essen"],"ässe","Mir ässed am zwölfi.",["iss","issisch","isst","ässed","ässed","ässed"]),
  ("trinken","","verb","beber","to drink","trínken","TRINK-en","Ich trinke Wasser.","Bebo água.","I drink water.",
   ["trinke","trinkst","trinkt","trinken","trinkt","trinken"],"trinke","Ich trink es Wasser.",["trink","trinksch","trinkt","trinked","trinked","trinked"]),
  ("möchten","","verb","queria, gostaria","would like","mœchten","MURSH-ten","Ich möchte Brot mit Käse.","Queria pão com queijo.","I'd like bread with cheese.",
   ["möchte","möchtest","möchte","möchten","möchtet","möchten"],"möchte","Ich möcht es Kafi.",["möcht","möchtisch","möcht","möchted","möchted","möchted"]),
 ],
 frases=[
  ("Ich habe Hunger.","Tenho fome.","I'm hungry.","Ich ha Hunger."),
  ("Ich habe Durst.","Tenho sede.","I'm thirsty.","Ich ha Durscht."),
  ("Was gibt es zum Frühstück?","O que há ao pequeno-almoço?","What's for breakfast?","Was gits zum Zmorge?"),
  ("Ich möchte Brot mit Käse.","Queria pão com queijo.","I'd like bread with cheese.","Ich möcht Brot mit Chäs."),
  ("Das schmeckt gut!","Isto sabe bem!","This tastes good!","Das isch fein!"),
  ("Guten Appetit!","Bom apetite!","Enjoy your meal!","En Guete!"),
 ],
 practice=[
  ("Ich esse einen Apfel.","Como uma maçã.","I'm eating an apple.","essen","esse"),
  ("Isst du gern Pizza?","Gostas de comer pizza?","Do you like eating pizza?","essen","Isst"),
  ("Wir trinken Milch.","Bebemos leite.","We drink milk.","trinken","trinken"),
  ("Er trinkt keinen Kaffee.","Ele não bebe café.","He doesn't drink coffee.","trinken","trinkt"),
  ("Möchtest du Wasser?","Queres água?","Would you like some water?","möchten","Möchtest"),
 ],
 cards=[
  ("Die Suppe ist heiss.","A sopa está quente.","The soup is hot."),
  ("Ich esse kein Fleisch.","Não como carne.","I don't eat meat."),
  ("Noch ein Stück, bitte.","Mais um bocado, por favor.","One more piece, please."),
  ("Ich bin satt.","Estou cheia.","I'm full."),
 ],
 dialog=[
  ("Papa","Was möchtest du essen?","O que queres comer?","What would you like to eat?"),
  ("Mia","Ein Brot mit Käse, bitte.","Um pão com queijo, por favor.","A bread with cheese, please."),
  ("Papa","Und was möchtest du trinken?","E o que queres beber?","And what would you like to drink?"),
  ("Mia","Milch, bitte. Danke!","Leite, por favor. Obrigada!","Milk, please. Thank you!"),
 ],
)

D[6] = dict(
 tip=("Na Suíça paga-se em francos (CHF): «zehn Franken fünfzig» = 10,50.",
      "In Switzerland money is francs (CHF): «zehn Franken fünfzig» = 10.50."),
 words=[
  ("kaufen","","verb","comprar","to buy","káufen","KOW-fen","Ich kaufe Milch und Brot.","Compro leite e pão.","I buy milk and bread.",
   ["kaufe","kaufst","kauft","kaufen","kauft","kaufen"],"chaufe","Ich chauf es Brot.",["chauf","chaufsch","chauft","chaufed","chaufed","chaufed"]),
  ("brauchen","","verb","precisar de","to need","bráurren","BROW-khen","Ich brauche eine Tasche.","Preciso de um saco.","I need a bag.",
   ["brauche","brauchst","braucht","brauchen","braucht","brauchen"],"bruuche","Ich bruuch Hilf.",["bruuch","bruuchsch","bruucht","bruuched","bruuched","bruuched"]),
  ("Geld","das","noun","dinheiro","money","guélt","gelt","Ich habe kein Geld.","Não tenho dinheiro.","I have no money.",None,"s Gäld","Ich ha kei Gäld.",None),
 ],
 frases=[
  ("Wie viel kostet das?","Quanto custa isto?","How much is this?","Wie vill choschtet das?"),
  ("Das ist zu teuer.","É demasiado caro.","That's too expensive.","Das isch z tüür."),
  ("Haben Sie Brot?","Tem pão?","Do you have bread?","Händ Sie Brot?"),
  ("Ich brauche eine Tasche.","Preciso de um saco.","I need a bag.","Ich bruuch e Täsche."),
  ("Kann ich mit Karte zahlen?","Posso pagar com cartão?","Can I pay by card?","Chan ich mit Charte zahle?"),
  ("Das ist alles, danke.","É tudo, obrigada.","That's all, thanks.","Das isch alles, merci."),
 ],
 practice=[
  ("Ich kaufe Milch und Brot.","Compro leite e pão.","I buy milk and bread.","kaufen","kaufe"),
  ("Was kaufst du?","O que compras?","What are you buying?","kaufen","kaufst"),
  ("Wir brauchen Äpfel.","Precisamos de maçãs.","We need apples.","brauchen","brauchen"),
  ("Brauchst du Hilfe?","Precisas de ajuda?","Do you need help?","brauchen","Brauchst"),
  ("Sie kauft ein Geschenk.","Ela compra um presente.","She is buying a present.","kaufen","kauft"),
 ],
 cards=[
  ("Der Laden ist heute zu.","A loja está fechada hoje.","The shop is closed today."),
  ("Das kostet zehn Franken.","Isto custa dez francos.","That costs ten francs."),
  ("Wo ist die Kasse?","Onde é a caixa?","Where is the checkout?"),
  ("Ich brauche eine Jacke.","Preciso de um casaco.","I need a jacket."),
 ],
 dialog=[
  ("Verkäuferin","Grüezi! Was brauchen Sie?","Olá! Do que precisa?","Hello! What do you need?"),
  ("Kundin","Ich brauche Milch. Wie viel kostet sie?","Preciso de leite. Quanto custa?","I need milk. How much is it?"),
  ("Verkäuferin","Zwei Franken.","Dois francos.","Two francs."),
  ("Kundin","Gut, ich kaufe sie. Danke!","Bem, levo. Obrigada!","Good, I'll take it. Thank you!"),
 ],
)

D[7] = dict(
 tip=("können / müssen + verbo no FIM da frase: Ich muss jetzt gehen.",
      "With können or müssen, the other verb jumps to the END: Ich muss jetzt gehen."),
 words=[
  ("können","","verb","poder, saber (fazer)","can","kœnen","KURN-en","Kannst du mir helfen?","Podes ajudar-me?","Can you help me?",
   ["kann","kannst","kann","können","könnt","können"],"chönne","Chasch mir hälfe?",["cha","chasch","cha","chönd","chönd","chönd"]),
  ("müssen","","verb","ter de, dever","have to, must","müssen","MUESS-en","Ich muss jetzt gehen.","Tenho de ir agora.","I have to go now.",
   ["muss","musst","muss","müssen","müsst","müssen"],"müesse","Ich mues jetzt gaa.",["mues","muesch","mues","müend","müend","müend"]),
 ],
 frases=[
  ("Können Sie mir helfen?","Pode ajudar-me?","Can you help me?","Chönd Sie mir hälfe?"),
  ("Können Sie das wiederholen, bitte?","Pode repetir, por favor?","Can you repeat that, please?","Chönd Sie das nomal säge?"),
  ("Langsam, bitte.","Devagar, por favor.","Slowly, please.",""),
  ("Ich verstehe nicht.","Não percebo.","I don't understand.","Ich verstah nöd."),
  ("Sprechen Sie Englisch?","Fala inglês?","Do you speak English?","Reded Sie Änglisch?"),
  ("Was heisst das?","O que quer dizer isso?","What does that mean?",""),
 ],
 practice=[
  ("Ich kann gut schwimmen.","Sei nadar bem.","I can swim well.","können","kann"),
  ("Kannst du mir helfen?","Podes ajudar-me?","Can you help me?","können","Kannst"),
  ("Wir können morgen spielen.","Podemos brincar amanhã.","We can play tomorrow.","können","können"),
  ("Ich muss jetzt gehen.","Tenho de ir agora.","I have to go now.","müssen","muss"),
  ("Du musst deine Hausaufgaben machen.","Tens de fazer os trabalhos de casa.","You have to do your homework.","müssen","musst"),
 ],
 cards=[
  ("Wo ist die Toilette?","Onde é a casa de banho?","Where is the toilet?"),
  ("Moment, bitte.","Um momento, por favor.","One moment, please."),
  ("Ich spreche nur ein bisschen Deutsch.","Só falo um pouco de alemão.","I only speak a little German."),
  ("Ich muss heute arbeiten.","Hoje tenho de trabalhar.","I have to work today."),
 ],
 dialog=[
  ("Mia","Entschuldigung, können Sie mir helfen?","Desculpe, pode ajudar-me?","Excuse me, can you help me?"),
  ("Frau","Ja, natürlich.","Sim, claro.","Yes, of course."),
  ("Mia","Wo ist die Toilette?","Onde é a casa de banho?","Where is the toilet?"),
  ("Frau","Da links.","Ali à esquerda.","Over there on the left."),
 ],
)

D[8] = dict(review=[4,5,6,7],
 tip=("Revisão falada: diz cada frase sem ler, depois carrega no 🔊 e compara.",
      "Speaking review: say each phrase without reading, then tap 🔊 and compare."),
 dialog=[
  ("Mama","Guten Morgen! Hast du Hunger?","Bom dia! Tens fome?","Good morning! Are you hungry?"),
  ("Mia","Ja! Ich möchte Brot mit Käse.","Sim! Queria pão com queijo.","Yes! I'd like bread with cheese."),
  ("Mama","Wir haben kein Brot. Wir müssen einkaufen.","Não temos pão. Temos de ir às compras.","We have no bread. We have to go shopping."),
  ("Mia","Kann ich mitkommen?","Posso ir também?","Can I come too?"),
  ("Mama","Ja, aber zieh dich schnell an!","Sim, mas veste-te depressa!","Yes, but get dressed quickly!"),
  ("Mia","Okay, ich bin in fünf Minuten fertig.","Está bem, fico pronta em cinco minutos.","OK, I'll be ready in five minutes."),
 ],
)

D[9] = dict(
 tip=("du = amigos, crianças, família · Sie = adultos que não conheces (formal).",
      "Say du to friends, children and family. Say Sie to grown-ups you don't know."),
 words=[
  ("heissen","","verb","chamar-se","to be called","háissen","HICE-en","Ich heisse Mia.","Chamo-me Mia.","My name is Mia.",
   ["heisse","heisst","heisst","heissen","heisst","heissen"],"heisse","Ich heisse Mia.",["heisse","heissisch","heisst","heissed","heissed","heissed"]),
  ("wohnen","","verb","morar, viver","to live (in a place)","vônen","VOH-nen","Ich wohne in Lissabon.","Moro em Lisboa.","I live in Lisbon.",
   ["wohne","wohnst","wohnt","wohnen","wohnt","wohnen"],"wohne","Ich wohne z Züri.",["wohne","wohnsch","wohnt","wohned","wohned","wohned"]),
  ("Familie","die","noun","família","family","famílie","fa-MEE-lee-uh","Meine Familie ist gross.","A minha família é grande.","My family is big.",None,"d Familie","Mini Familie isch gross.",None),
 ],
 frases=[
  ("Wie heisst du?","Como te chamas?","What's your name?","Wie heissisch du?"),
  ("Ich heisse Mia.","Chamo-me Mia.","My name is Mia.",""),
  ("Wie alt bist du?","Quantos anos tens?","How old are you?","Wie alt bisch du?"),
  ("Ich bin sieben Jahre alt.","Tenho sete anos.","I'm seven years old.","Ich bi sibe."),
  ("Das ist meine Mama.","Esta é a minha mãe.","This is my mum.","Das isch mis Mami."),
  ("Freut mich!","Muito prazer!","Nice to meet you!","Freut mi!"),
 ],
 practice=[
  ("Mein Bruder heisst Tom.","O meu irmão chama-se Tom.","My brother is called Tom.","heissen","heisst"),
  ("Wie heissen Sie?","Como se chama?","What is your name? (formal)","heissen","heissen"),
  ("Ich wohne in Lissabon.","Moro em Lisboa.","I live in Lisbon.","wohnen","wohne"),
  ("Wo wohnst du?","Onde moras?","Where do you live?","wohnen","wohnst"),
  ("Meine Oma wohnt in der Schweiz.","A minha avó mora na Suíça.","My grandma lives in Switzerland.","wohnen","wohnt"),
 ],
 cards=[
  ("Ich habe eine Schwester.","Tenho uma irmã.","I have a sister."),
  ("Mein Papa arbeitet viel.","O meu pai trabalha muito.","My dad works a lot."),
  ("Das ist mein Freund Leo.","Este é o meu amigo Leo.","This is my friend Leo."),
  ("Wir sind vier in der Familie.","Somos quatro na família.","There are four of us in the family."),
 ],
 dialog=[
  ("Leo","Hallo! Wie heisst du?","Olá! Como te chamas?","Hi! What's your name?"),
  ("Mia","Ich heisse Mia. Und du?","Chamo-me Mia. E tu?","My name is Mia. And you?"),
  ("Leo","Ich bin Leo. Wie alt bist du?","Sou o Leo. Quantos anos tens?","I'm Leo. How old are you?"),
  ("Mia","Ich bin sieben.","Tenho sete.","I'm seven."),
 ],
)

D[10] = dict(
 tip=("gern + verbo = gostar de fazer: Ich spiele gern. (gosto de brincar)",
      "Add gern to say you like doing something: Ich spiele gern = I like playing."),
 words=[
  ("spielen","","verb","brincar, jogar","to play","chpílen","SHPEE-len","Wir spielen im Park.","Brincamos no parque.","We play in the park.",
   ["spiele","spielst","spielt","spielen","spielt","spielen"],"spile","Mir spiled dusse.",["spil","spilsch","spilt","spiled","spiled","spiled"]),
  ("Freund","der","noun","amigo","friend (boy)","fróint","froynt","Das ist mein Freund Leo.","Este é o meu amigo Leo.","This is my friend Leo.",None,"de Fründ","Das isch min Fründ.",None),
  ("Freundin","die","noun","amiga","friend (girl)","fróindin","FROYN-din","Meine Freundin heisst Lara.","A minha amiga chama-se Lara.","My friend is called Lara.",None,"d Fründin","Mini Fründin heisst Lara.",None),
 ],
 frases=[
  ("Willst du mit mir spielen?","Queres brincar comigo?","Do you want to play with me?","Wotsch mit mir spile?"),
  ("Ich habe keine Lust.","Não me apetece.","I don't feel like it.","Ich ha kei Luscht."),
  ("Du bist dran!","É a tua vez!","It's your turn!","Du bisch dra!"),
  ("Das ist meins!","Isso é meu!","That's mine!","Das isch mis!"),
  ("Komm, wir spielen draussen!","Anda, vamos brincar lá fora!","Come on, let's play outside!","Chumm, mir spiled dusse!"),
  ("Das ist nicht fair!","Isso não é justo!","That's not fair!","Das isch nöd fair!"),
 ],
 practice=[
  ("Ich spiele gern Fussball.","Gosto de jogar futebol.","I like playing football.","spielen","spiele"),
  ("Spielst du mit?","Jogas connosco?","Are you playing too?","spielen","Spielst"),
  ("Wir spielen im Park.","Brincamos no parque.","We play in the park.","spielen","spielen"),
  ("Sie spielt mit ihrer Puppe.","Ela brinca com a boneca.","She plays with her doll.","spielen","spielt"),
  ("Spielt ihr Verstecken?","Vocês brincam às escondidas?","Are you playing hide-and-seek?","spielen","Spielt"),
 ],
 cards=[
  ("Meine Freundin heisst Lara.","A minha amiga chama-se Lara.","My friend is called Lara."),
  ("Hast du Lust auf ein Spiel?","Apetece-te um jogo?","Do you fancy a game?"),
  ("Wer gewinnt?","Quem ganha?","Who's winning?"),
  ("Komm zu mir!","Vem ter comigo!","Come over to me!"),
 ],
 dialog=[
  ("Lara","Hast du Lust zu spielen?","Apetece-te brincar?","Do you feel like playing?"),
  ("Mia","Ja! Was spielen wir?","Sim! A que brincamos?","Yes! What shall we play?"),
  ("Lara","Verstecken! Du zählst bis zehn.","Às escondidas! Tu contas até dez.","Hide-and-seek! You count to ten."),
  ("Mia","Okay! Eins, zwei, drei…","Está bem! Um, dois, três…","OK! One, two, three…"),
 ],
)

D[11] = dict(
 tip=("lesen muda a vogal: ich lese, du liest, er liest.",
      "lesen changes a little: ich lese, but du liest, er liest."),
 words=[
  ("lernen","","verb","aprender, estudar","to learn, to study","lérnen","LAIR-nen","Ich lerne Deutsch.","Aprendo alemão.","I'm learning German.",
   ["lerne","lernst","lernt","lernen","lernt","lernen"],"lerne","Ich lern Dütsch.",["lern","lernsch","lernt","lerned","lerned","lerned"]),
  ("lesen","","verb","ler","to read","lêzen","LAY-zen","Ich lese ein Buch.","Leio um livro.","I'm reading a book.",
   ["lese","liest","liest","lesen","lest","lesen"],"läse","Ich lis es Buech.",["lis","lisisch","list","läsed","läsed","läsed"]),
  ("schreiben","","verb","escrever","to write","chráiben","SHRY-ben","Ich schreibe meinen Namen.","Escrevo o meu nome.","I write my name.",
   ["schreibe","schreibst","schreibt","schreiben","schreibt","schreiben"],"schriibe","Ich schriib en Brief.",["schriib","schriibsch","schriibt","schriibed","schriibed","schriibed"]),
 ],
 frases=[
  ("Ich gehe in die Schule.","Vou para a escola.","I'm going to school.","Ich gang i d Schuel."),
  ("Was lernst du heute?","O que aprendes hoje?","What are you learning today?","Was lernsch hüt?"),
  ("Ich habe eine Frage.","Tenho uma pergunta.","I have a question.","Ich ha e Frag."),
  ("Wie schreibt man das?","Como se escreve isso?","How do you spell that?","Wie schriibt mer das?"),
  ("Ich bin fertig!","Já acabei!","I'm finished!","Ich bi fertig!"),
  ("Darf ich auf die Toilette?","Posso ir à casa de banho?","May I go to the toilet?","Törf ich uf d Toilette?"),
 ],
 practice=[
  ("Ich lerne Deutsch.","Aprendo alemão.","I'm learning German.","lernen","lerne"),
  ("Wir lernen zusammen.","Aprendemos juntos.","We learn together.","lernen","lernen"),
  ("Sie liest ein Buch.","Ela lê um livro.","She is reading a book.","lesen","liest"),
  ("Ich lese gern.","Gosto de ler.","I like reading.","lesen","lese"),
  ("Schreibst du deinen Namen?","Escreves o teu nome?","Are you writing your name?","schreiben","Schreibst"),
 ],
 cards=[
  ("Die Lehrerin ist nett.","A professora é simpática.","The teacher is nice."),
  ("Ich brauche einen Bleistift.","Preciso de um lápis.","I need a pencil."),
  ("Die Pause ist um zehn.","O intervalo é às dez.","Break is at ten."),
  ("Mathe ist mein Lieblingsfach.","Matemática é a minha disciplina preferida.","Maths is my favourite subject."),
 ],
 dialog=[
  ("Lehrerin","Guten Morgen, Kinder!","Bom dia, meninos!","Good morning, children!"),
  ("Mia","Guten Morgen! Ich habe eine Frage.","Bom dia! Tenho uma pergunta.","Good morning! I have a question."),
  ("Lehrerin","Ja, bitte?","Sim, diz?","Yes, please?"),
  ("Mia","Wie schreibt man «Schule»?","Como se escreve «Schule»?","How do you spell «Schule»?"),
 ],
)

D[12] = dict(
 tip=("ins Bett = para a cama (movimento) · im Bett = na cama.",
      "ins Bett = going to bed · im Bett = already in bed."),
 words=[
  ("schlafen","","verb","dormir","to sleep","chláfen","SHLAH-fen","Das Baby schläft.","O bebé está a dormir.","The baby is sleeping.",
   ["schlafe","schläfst","schläft","schlafen","schlaft","schlafen"],"schlafe","Ich schlaf guet.",["schlaf","schlafsch","schlaft","schlafed","schlafed","schlafed"]),
  ("waschen","","verb","lavar","to wash","váchen","VASH-en","Ich wasche meine Hände.","Lavo as mãos.","I wash my hands.",
   ["wasche","wäschst","wäscht","waschen","wascht","waschen"],"wäsche","Ich wäsch mer d Händ.",["wäsch","wäschsch","wäscht","wäsched","wäsched","wäsched"]),
  ("Bett","das","noun","cama","bed","bét","bet","Ich gehe ins Bett.","Vou para a cama.","I'm going to bed.",None,"s Bett","Ich gang is Bett.",None),
 ],
 frases=[
  ("Ich gehe ins Bett.","Vou para a cama.","I'm going to bed.","Ich gang is Bett."),
  ("Gute Nacht!","Boa noite!","Good night!","Guet Nacht!"),
  ("Schlaf gut!","Dorme bem!","Sleep well!","Schlaf guet!"),
  ("Das Wasser ist zu heiss.","A água está demasiado quente.","The water is too hot.","S Wasser isch z heiss."),
  ("Wo ist mein Pyjama?","Onde está o meu pijama?","Where are my pyjamas?","Wo isch min Pyjama?"),
  ("Mach bitte das Licht aus.","Apaga a luz, por favor.","Please turn off the light.","Mach bitte s Liecht us."),
 ],
 practice=[
  ("Ich schlafe acht Stunden.","Durmo oito horas.","I sleep for eight hours.","schlafen","schlafe"),
  ("Schläfst du schon?","Já estás a dormir?","Are you asleep already?","schlafen","Schläfst"),
  ("Das Baby schläft.","O bebé está a dormir.","The baby is sleeping.","schlafen","schläft"),
  ("Ich wasche meine Hände.","Lavo as mãos.","I wash my hands.","waschen","wasche"),
  ("Wäschst du deine Haare?","Lavas o cabelo?","Are you washing your hair?","waschen","Wäschst"),
 ],
 cards=[
  ("Ich nehme ein Bad.","Tomo banho de imersão.","I'm having a bath."),
  ("Mein Zimmer ist klein.","O meu quarto é pequeno.","My room is small."),
  ("Ich habe Angst im Dunkeln.","Tenho medo do escuro.","I'm scared of the dark."),
  ("Liest du mir eine Geschichte vor?","Lês-me uma história?","Will you read me a story?"),
 ],
 dialog=[
  ("Oma","Es ist acht Uhr. Zeit fürs Bett!","São oito horas. Hora da cama!","It's eight o'clock. Bedtime!"),
  ("Mia","Noch fünf Minuten, bitte!","Mais cinco minutos, por favor!","Five more minutes, please!"),
  ("Oma","Nein. Zähne putzen und ins Bett.","Não. Lavar os dentes e para a cama.","No. Brush your teeth and off to bed."),
  ("Mia","Okay. Gute Nacht, Oma!","Está bem. Boa noite, avó!","OK. Good night, Grandma!"),
 ],
)

D[13] = dict(
 tip=("Mein Kopf tut weh (uma coisa) · Meine Füsse tun weh (várias).",
      "Mein Kopf tut weh = my head hurts (one thing) · Meine Füsse tun weh = my feet hurt (two or more)."),
 words=[
  ("wehtun","","verb","doer","to hurt","vê-tun","VAY-toon","Mein Bauch tut weh.","Dói-me a barriga.","My tummy hurts.",
   ["tue weh","tust weh","tut weh","tun weh","tut weh","tun weh"],"weh tue","Min Buuch tuet weh.",None),
  ("Kopf","der","noun","cabeça","head","kópf","kopf","Mein Kopf tut weh.","Dói-me a cabeça.","My head hurts.",None,"de Chopf","Min Chopf tuet weh.",None),
  ("Bauch","der","noun","barriga","tummy, belly","báurr","bowkh","Mein Bauch ist voll.","A minha barriga está cheia.","My tummy is full.",None,"de Buuch","Min Buuch tuet weh.",None),
 ],
 frases=[
  ("Mir geht es nicht gut.","Não me sinto bem.","I don't feel well.","Mir gaht's nöd guet."),
  ("Mein Bauch tut weh.","Dói-me a barriga.","My tummy hurts.","Min Buuch tuet weh."),
  ("Ich habe Fieber.","Tenho febre.","I have a fever.","Ich ha Fieber."),
  ("Ich bin krank.","Estou doente.","I'm sick.","Ich bi chrank."),
  ("Ich brauche einen Arzt.","Preciso de um médico.","I need a doctor.","Ich bruuch en Dokter."),
  ("Gute Besserung!","As melhoras!","Get well soon!","Gueti Besserig!"),
 ],
 practice=[
  ("Mein Kopf tut weh.","Dói-me a cabeça.","My head hurts.","wehtun","tut"),
  ("Tut dein Bein weh?","Dói-te a perna?","Does your leg hurt?","wehtun","Tut"),
  ("Meine Füsse tun weh.","Doem-me os pés.","My feet hurt.","wehtun","tun"),
  ("Wo tut es weh?","Onde dói?","Where does it hurt?","wehtun","tut"),
  ("Mein Zahn tut sehr weh.","O meu dente dói muito.","My tooth hurts a lot.","wehtun","tut"),
 ],
 cards=[
  ("Ich habe Husten.","Tenho tosse.","I have a cough."),
  ("Ich muss zum Arzt.","Tenho de ir ao médico.","I have to go to the doctor."),
  ("Nimm diese Tablette.","Toma este comprimido.","Take this tablet."),
  ("Ich bleibe heute zu Hause.","Hoje fico em casa.","I'm staying at home today."),
 ],
 dialog=[
  ("Ärztin","Hallo! Was fehlt dir?","Olá! O que tens?","Hello! What's wrong?"),
  ("Mia","Mein Bauch tut weh.","Dói-me a barriga.","My tummy hurts."),
  ("Ärztin","Hast du Fieber?","Tens febre?","Do you have a fever?"),
  ("Mia","Nein, aber ich bin müde.","Não, mas estou cansada.","No, but I'm tired."),
 ],
)

D[14] = dict(review=[9,10,11,12,13],
 tip=("Revisão falada: faz as duas partes do diálogo em voz alta.",
      "Speaking review: say both parts of the dialogue out loud."),
 dialog=[
  ("Leo","Hallo Mia! Willst du spielen?","Olá Mia! Queres brincar?","Hi Mia! Do you want to play?"),
  ("Mia","Nein, ich bin krank. Mein Kopf tut weh.","Não, estou doente. Dói-me a cabeça.","No, I'm sick. My head hurts."),
  ("Leo","Oh nein! Gute Besserung!","Oh não! As melhoras!","Oh no! Get well soon!"),
  ("Mia","Danke. Morgen gehe ich wieder in die Schule.","Obrigada. Amanhã volto à escola.","Thanks. Tomorrow I'm going back to school."),
  ("Leo","Super! Dann spielen wir in der Pause.","Boa! Então brincamos no intervalo.","Great! Then we'll play at break."),
  ("Mia","Ja! Bis morgen!","Sim! Até amanhã!","Yes! See you tomorrow!"),
 ],
)
