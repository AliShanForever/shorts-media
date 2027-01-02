import json,re
# who,speed,gap | pieces "hindi|roman" separated by " / "
F={}
F['phool']=(dict(N="st:8:.55,st:6:.45",S="st:8:.55,st:6:.45",L="st:4:.55,st:1:.45",R="st:3:.55,st:1:.45"),'''
N .74 .5 अस्पताल में|Aspataal mein / मुझसे मिलने कोई नहीं आता था|mujhse milne koi nahin aata tha
N .75 .5 पर हर सुबह, मेरे सिरहाने|Par har subah, mere sirhaane / एक ताज़ा फूल रखा होता था|ek taaza phool rakha hota tha
N .74 .6 साथ में पर्ची, जल्दी ठीक हो जाओ|Saath mein parchi, jaldi theek ho jao / आपका बेटा|aapka beta
S .74 .6 देखा सिस्टर?|Dekha sister? / मेरा बेटा मुझे भूला नहीं|Mera beta mujhe bhoola nahin
N .75 .7 नर्स नूर, बस मुस्कुरा देती थी|Nurse Noor, bas muskura deti thi
N .75 .6 उस एक फूल के सहारे|Us ek phool ke sahaare / मैं फिर से चलने लगा|main phir se chalne laga
N .75 .5 छुट्टी वाले दिन|Chhutti wale din / मैं फूल वाली के पास पहुँचा|main phool wali ke paas pahuncha
S .74 .6 मेरा बेटा रोज़|Mera beta roz / यहीं से फूल लेता है ना?|yahin se phool leta hai na?
L .74 1.3 बेटा? बाबूजी, फूल तो रोज़|Beta? Babuji, phool to roz / एक नर्स ले जाती है|ek nurse le jaati hai
S .73 1.1 बेटी, तुमने झूठ क्यों लिखा?|Beti, tumne jhooth kyun likha?
R .72 2.3 दवाई से बदन ठीक होता है, बाबा|Dawai se badan theek hota hai, Baba / दिल तो, उम्मीद से ठीक होता है|dil to, ummeed se theek hota hai
N .75 .8 अब हर सुबह, मैं वहाँ फूल ले जाता हूँ|Ab har subah, main wahan phool le jaata hoon / उनके लिए, जिनका कोई नहीं आता|unke liye, jinka koi nahin aata
N .74 .3 किसी अकेले को|Kisi akele ko / आज एक फूल दे देना|aaj ek phool de dena''')
F['udhaar']=(dict(N="st:7:.55,st:5:.45",S="st:7:.55,st:5:.45",B="st:2:.65,st:3:.35",K="st:6:.5,st:8:.5"),'''
N .76 .4 स्कूल नदी के उस पार था|School nadi ke us paar tha / और मेरे पास, नाव के पैसे नहीं थे|aur mere paas, naav ke paise nahin the
K .72 .6 बैठ जा, बेटा। उधार लिख लूँगा|Baith ja, beta. Udhaar likh loonga
N .76 .5 वो हर रोज़, एक पुरानी कॉपी में|Wo har roz, ek purani copy mein / कुछ लिखते थे|kuch likhte the
B .78 .4 बाबा, कितना उधार हुआ?|Baba, kitna udhaar hua?
K .72 .8 बहुत हो गया है|Bahut ho gaya hai / बड़ा हो कर चुकाना|bada ho kar chukana
N .76 .8 दस साल, धूप हो या बारिश|Das saal, dhoop ho ya baarish / नाव कभी नहीं रुकी|naav kabhi nahin ruki
N .76 .6 मैं इंजीनियर बना|Main engineer bana / और एक दिन, उधार चुकाने लौटा|aur ek din, udhaar chukaane lauta
S .76 .6 बाबा, हिसाब कर दो|Baba, hisaab kar do / कितने पैसे हुए?|Kitne paise hue?
N .75 1.0 उन्होंने कॉपी खोल कर|Unhone copy khol kar / मेरे हाथ में रख दी|mere haath mein rakh di
N .74 1.2 लिखा था, आज कानू पहली बार स्कूल गया|Likha tha, aaj Kanu pehli baar school gaya / आज कानू पास हो गया|aaj Kanu paas ho gaya
K .70 2.3 पैसे कब लिखे, बेटा?|Paise kab likhe, beta? / मैं तो, तेरी कहानी लिख रहा था|Main to, teri kahani likh raha tha
N .75 .9 मैंने उस नदी पर पुल बनाया|Maine us nadi par pul banaya / और नाम रखा, भोला पुल|aur naam rakha, Bhola Pul
N .74 .3 जिसने आपको पार लगाया|Jisne aapko paar lagaya / आज उसे याद कर लेना|aaj use yaad kar lena''')
F['gudiya']=(dict(N="st:0:.55,st:4:.45",S="st:0:.55,st:4:.45",B="st:3:.5,st:2:.5",H="st:6:.62,st:7:.38"),'''
N .78 .5 हमारे मोहल्ले में|Hamare mohalle mein / सब पहलवान से डरते थे|sab pehelwan se darte the
N .78 .4 एक दिन, वो दुकान से|Ek din, wo dukaan se / गुलाबी ऊन और सुई ख़रीद रहा था|gulabi oon aur sui khareed raha tha
B .80 .7 पहलवान, और गुलाबी ऊन?|Pehelwan, aur gulabi oon?
N .78 .5 रोज़ शाम, वो एक थैला ले कर|Roz shaam, wo ek thaila le kar / कहीं जाता था|kahin jaata tha
N .78 .7 हम दोनों, छुप कर पीछे गए|Hum dono, chhup kar peechhe gaye
N .77 .6 एक पुराने घर में, बहुत सारे बच्चे|Ek purane ghar mein, bahut saare bachche / उसका इंतज़ार कर रहे थे|uska intezaar kar rahe the
N .76 1.0 थैले से निकली|Thaile se nikli / हाथ से सिली हुई गुड़िया|haath se sili hui gudiya
N .76 .9 ये उन बच्चों का घर था|Ye un bachchon ka ghar tha / जिनका कोई नहीं होता|jinka koi nahin hota
S .78 1.1 पहलवान चाचा, आप गुड़िया बनाते हो?|Pehelwan Chacha, aap gudiya banate ho?
H .71 2.3 मैं इसी घर में पला हूँ, बेटा|Main isi ghar mein pala hoon, beta / मेरे पास कभी|mere paas kabhi / एक भी खिलौना नहीं था|ek bhi khilauna nahin tha
N .77 .7 उस रात, हम अपने|Us raat, hum apne / सारे खिलौने ले आए|saare khilaune le aaye
N .77 .9 अब हमें, उससे डर नहीं लगता|Ab hamein, usse dar nahin lagta
N .76 .3 किसी का चेहरा देख कर|Kisi ka chehra dekh kar / उसका दिल मत पढ़ लेना|uska dil mat padh lena''')
F['dabba']=(dict(N="st:5:.55,st:6:.45",S="st:1:.55,st:0:.45",K="st:8:.52,st:7:.48",V="st:9:.6,st:8:.4",P="st:2:.6,st:4:.4"),'''
N .76 .4 मिठाई की दुकान पर|Mithai ki dukaan par / एक डिब्बा हमेशा अलग रखा रहता था|ek dabba hamesha alag rakha rehta tha
N .76 .5 उस पर लिखा था, बिक गया|Us par likha tha, bik gaya
V .76 .4 दुगने पैसे दूँगा। ये डिब्बा दे दो|Dugne paise doonga. Ye dabba de do
K .73 .7 माफ़ करना साहब, ये बिक चुका है|Maaf karna sahab, ye bik chuka hai
N .76 .8 पर उसे लेने, कभी कोई नहीं आता था|Par use lene, kabhi koi nahin aata tha
N .75 .7 एक शाम, एक माँ|Ek shaam, ek maa / अपनी बेटी के लिए सिक्के गिन रही थी|apni beti ke liye sikke gin rahi thi
K .72 1.0 बहन, ये डिब्बा आपका है|Behen, ye dabba aapka hai / कोई पैसे दे गया है|koi paise de gaya hai
S .79 1.0 काका, रोज़ पैसे कौन देता है?|Kaka, roz paise kaun deta hai?
K .70 2.2 बचपन में, मैं भी ऐसे ही बाहर खड़ा था|Bachpan mein, main bhi aise hi bahar khada tha / उस दिन किसी ने, मेरे लिए|us din kisi ne, mere liye / एक डिब्बा ख़रीदा था|ek dabba khareeda tha
N .76 .5 बीस साल बाद, एक लड़की दुकान पर आई|Bees saal baad, ek ladki dukaan par aayi
P .74 1.5 काका, आज का डिब्बा|Kaka, aaj ka dabba / मैं ख़रीद रही हूँ|main khareed rahi hoon
N .75 .8 नेकी का डिब्बा, कभी ख़ाली नहीं होता|Neki ka dabba, kabhi khaali nahin hota
N .75 .3 आज किसी के लिए|Aaj kisi ke liye / एक डिब्बा ख़रीद लेना|ek dabba khareed lena''')
F['shrota']=(dict(N="st:7:.52,st:8:.48",S="st:7:.52,st:8:.48",K="st:6:.58,st:9:.42"),'''
N .76 .4 रात के दो बजे, मेरा रेडियो शो आता था|Raat ke do baje, mera radio show aata tha / और सुनने वाला कोई नहीं था|aur sunne wala koi nahin tha
S .76 .7 हैलो दोस्तों। कोई है वहाँ?|Hello doston. Koi hai wahan?
N .76 .5 बस हर सोमवार, एक चिट्ठी आती|Bas har somvaar, ek chitthi aati / बिना नाम की|bina naam ki
N .75 .7 लिखा होता, आज का गाना अच्छा था|Likha hota, aaj ka gaana achha tha / बोलते रहना|bolte rehna
N .76 .5 फिर एक रात, मैंने हार मान ली|Phir ek raat, maine haar maan li
S .73 1.0 दोस्तों, ये मेरा आख़िरी शो है|Doston, ye mera aakhri show hai
N .75 .6 बाहर निकला, तो गेट पर|Bahar nikla, to gate par / चौकीदार रो रहा था|chowkidar ro raha tha
N .75 1.1 उसके हाथ में, एक छोटा सा रेडियो था|Uske haath mein, ek chhota sa radio tha / और एक नीली क़लम|aur ek neeli qalam
S .74 1.1 चाचा, वो चिट्ठियाँ, आप लिखते थे?|Chacha, wo chitthiyan, aap likhte the?
K .70 2.3 तू सोचता था, अकेला बोल रहा है|Tu sochta tha, akela bol raha hai / मैं भी तो, अकेला सुन रहा था|main bhi to, akela sun raha tha
N .75 .4 अगली रात, मैंने माइक पर कहा|Agli raat, maine mic par kaha
S .75 1.3 ये गाना, मेरे पहले दोस्त के नाम|Ye gaana, mere pehle dost ke naam
N .75 .3 जो आपको चुपचाप सुनता है|Jo aapko chupchaap sunta hai / आज उसे शुक्रिया कह देना|aaj use shukriya keh dena''')
F['kursi']=(dict(N="st:1:.52,st:2:.48",S="st:1:.52,st:2:.48",K="st:9:.55,st:7:.45",D="st:4:.5,st:3:.5"),'''
N .76 .4 हर साल, एक बाबा|Har saal, ek Baba / फ़ोटो खिंचवाने आते थे|photo khinchwane aate the
N .76 .4 और साथ में, एक ख़ाली कुर्सी रखवाते थे|Aur saath mein, ek khaali kursi rakhwate the
S .78 .5 बाबा, ये कुर्सी हटा दूँ?|Baba, ye kursi hata doon?
K .71 .8 नहीं बेटी, इसे रहने दो|Nahin beti, ise rehne do
N .75 .8 दस साल, दस तस्वीरें|Das saal, das tasveerein / बाबा बूढ़े होते गए, कुर्सी ख़ाली रही|Baba boodhe hote gaye, kursi khaali rahi
N .76 .6 मैंने वो तस्वीरें|Maine wo tasveerein / अपनी दुकान की खिड़की में लगा दीं|apni dukaan ki khidki mein laga deen
N .76 .6 एक दिन, एक औरत वहाँ रुकी|Ek din, ek aurat wahan ruki / और रोने लगी|aur rone lagi
D .73 .7 ये, मेरे अब्बा हैं|Ye, mere Abba hain
N .75 .9 बरसों पहले, एक झगड़े के बाद|Barson pehle, ek jhagde ke baad / वो घर छोड़ गई थी|wo ghar chhod gayi thi
D .72 1.1 अब्बा, मेरी कुर्सी अभी भी ख़ाली है?|Abba, meri kursi abhi bhi khaali hai?
K .69 2.3 ख़ाली कहाँ थी, बेटी?|Khaali kahan thi, beti? / वो तो, तेरी थी|Wo to, teri thi
N .75 .9 उस साल की तस्वीर में|Us saal ki tasveer mein / कोई कुर्सी ख़ाली नहीं थी|koi kursi khaali nahin thi
N .74 .3 कोई रूठा है|Koi rootha hai / तो आज उसे बुला लेना|to aaj use bula lena''')
F['bhool']=(dict(N="st:3:.52,st:4:.48",S="st:3:.52,st:4:.48",A="st:0:.52,st:1:.48"),'''
N .76 .5 मेरी दादी, सब कुछ भूलने लगी थीं|Meri Dadi, sab kuch bhoolne lagi theen
N .76 .5 चश्मा फ़्रिज में, और चाय में नमक|Chashma fridge mein, aur chai mein namak
N .76 .6 पूरे घर में, उनकी पर्चियाँ लगी थीं|Poore ghar mein, unki parchiyan lagi theen / गैस बंद करो, दवाई खाओ|gas band karo, dawai khao
A .71 1.1 बेटी, तुम कौन हो?|Beti, tum kaun ho?
N .75 .7 उस दिन, मैं बहुत रोई|Us din, main bahut royi / मुझे लगा, दादी मुझे भूल गईं|mujhe laga, Dadi mujhe bhool gayin
N .75 .5 रात को, उनके तकिए के नीचे|Raat ko, unke takiye ke neeche / एक डायरी मिली|ek diary mili
N .75 .7 हर पन्ने पर, हर सुबह|Har panne par, har subah / एक ही बात लिखी थी|ek hi baat likhi thi
A .70 1.3 ये तन्वी है, मेरी पोती|Ye Tanvi hai, meri poti / इसे बहुत प्यार करना|ise bahut pyaar karna
S .75 1.0 दादी, आप ये रोज़ लिखती हो?|Dadi, aap ye roz likhti ho?
A .69 2.3 नाम भूल जाती हूँ, बेटी|Naam bhool jaati hoon, beti / प्यार ना भूल जाऊँ, इसलिए|pyaar na bhool jaoon, isliye
N .75 .5 अब हर सुबह, मैं उन्हें बताती हूँ|Ab har subah, main unhein batati hoon
S .75 1.3 मैं तन्वी हूँ, आपकी पोती|Main Tanvi hoon, aapki poti
N .74 .3 जो आपको भूलने लगें|Jo aapko bhoolne lagein / आप उन्हें मत भूलना|aap unhein mat bhoolna''')
F['eent']=(dict(N="st:2:.52,st:0:.48",S="st:2:.52,st:0:.48",B="st:1:.5,st:3:.5",M="st:4:.62,st:0:.38",G="st:5:.5,st:9:.5"),'''
N .76 .4 मेरी माँ, ईंटें उठाती थी|Meri maa, eentein uthati thi / उसने एक बड़ा सा स्कूल बनाया|usne ek bada sa school banaya
B .79 .7 माँ, मैं भी यहाँ पढ़ूँगी?|Maa, main bhi yahan padhoongi?
N .75 .7 माँ चुप रही|Maa chup rahi / बस एक ईंट पर, कुछ लिखती रही|bas ek eent par, kuch likhti rahi
N .76 .4 जिस दिन स्कूल खुला|Jis din school khula / हमें अंदर नहीं जाने दिया|hamein andar nahin jaane diya
G .75 .9 ये जगह, तुम्हारे लिए नहीं है|Ye jagah, tumhare liye nahin hai
M .72 1.0 रो मत, एक दिन तू|Ro mat, ek din tu / इसी दरवाज़े से अंदर जाएगी|isi darwaze se andar jayegi
N .75 .7 बीस साल बाद, मैं उसी स्कूल की|Bees saal baad, main usi school ki / प्रिंसिपल बन कर आई|principal ban kar aayi
N .75 .5 एक दीवार के कोने में|Ek deewar ke kone mein / मुझे वो ईंट मिली|mujhe wo eent mili
N .73 1.2 उस पर लिखा था, चंदा|Us par likha tha, Chanda
S .75 1.0 माँ, ये तुमने कब लिखा?|Maa, ye tumne kab likha?
M .70 2.3 हमें अंदर नहीं आने देते थे, बेटी|Hamein andar nahin aane dete the, beti / तो मैंने, तेरा नाम अंदर रख दिया|to maine, tera naam andar rakh diya
N .75 .7 हम सब, किसी की मेहनत की|Hum sab, kisi ki mehnat ki / ईंट पर खड़े हैं|eent par khade hain
N .74 .3 आज उसे, सलाम कर लेना|Aaj use, salaam kar lena''')
F['deewar']=(dict(N="st:0:.58,st:2:.42",K="st:8:.58,st:5:.42",P="st:6:.54,st:7:.46"),'''
N .78 .5 मेरे नाना और उनके पड़ोसी|Mere Nana aur unke padosi / दस साल से बात नहीं करते थे|das saal se baat nahin karte the
N .78 .4 बीच में एक दीवार थी|Beech mein ek deewar thi / और उस पर झुका, नींबू का पेड़|aur us par jhuka, nimbu ka ped
K .76 .2 ये पेड़ मेरा है!|Ye ped mera hai!
P .76 .7 पर जड़ मेरी तरफ़ है!|Par jad meri taraf hai!
N .78 .5 दोनों रोज़ लड़ते|Dono roz ladte / पर पेड़, हमेशा हरा भरा रहता|par ped, hamesha hara bhara rehta
N .78 .6 मैं सोचती, इसे पानी कौन देता है?|Main sochti, ise paani kaun deta hai?
N .77 .5 एक रात, मैं छुप कर बैठ गई|Ek raat, main chhup kar baith gayi
N .77 .7 पहले नाना आए|Pehle Nana aaye / और चुपके से पानी डाल गए|aur chupke se paani daal gaye
N .77 .6 फिर दीवार के उस तरफ़ से|Phir deewar ke us taraf se / एक और लोटा निकला|ek aur lota nikla
N .77 .9 अगली रात, दोनों के लोटे टकरा गए|Agli raat, dono ke lote takra gaye
K .72 1.1 तू? तू पानी क्यों देता है?|Tu? Tu paani kyun deta hai?
P .69 2.3 ये सूख जाता|Ye sookh jaata / तो मैं लड़ता किस से, यार?|to main ladta kis se, yaar?
N .77 .9 अगली सुबह, दीवार में|Agli subah, deewar mein / एक दरवाज़ा था|ek darwaza tha
N .76 .3 किसी पुराने दोस्त से रूठे हो?|Kisi purane dost se roothe ho? / आज उसे मना लेना|Aaj use mana lena''')
F['ghadi']=(dict(N="st:5:.52,st:7:.48",S="st:5:.52,st:7:.48",K="st:9:.52,st:6:.48"),'''
N .76 .4 हमारे घर की घड़ी|Hamare ghar ki ghadi / दस मिनट आगे चलती थी|das minute aage chalti thi
S .78 .4 पापा, इसे ठीक क्यों नहीं करते?|Papa, ise theek kyun nahin karte?
K .72 .7 चलने दे। देर नहीं होगी|Chalne de. Der nahin hogi
N .77 .5 मैं रोज़ भागता हुआ तैयार होता|Main roz bhaagta hua taiyaar hota / फिर पता चलता, अभी दस मिनट बाक़ी हैं|phir pata chalta, abhi das minute baaki hain
K .72 .8 आ, बैठ। चाय पी ले|Aa, baith. Chai pi le
N .76 .5 फिर शहर में नौकरी मिली|Phir sheher mein naukri mili / नया घर, नई घड़ी, सही समय|naya ghar, nayi ghadi, sahi samay
N .75 .8 पर वहाँ, मेरे पास|Par wahan, mere paas / किसी के लिए एक मिनट नहीं था|kisi ke liye ek minute nahin tha
N .75 .8 एक दिन घर लौटा, तो पापा अकेले बैठे थे|Ek din ghar lauta, to Papa akele baithe the / दो कप चाय के साथ|do cup chai ke saath
S .75 1.1 पापा, अब तो मैं यहाँ नहीं रहता|Papa, ab to main yahan nahin rehta / फिर घड़ी आगे क्यों है?|phir ghadi aage kyun hai?
K .69 2.3 घड़ी तेज़ नहीं थी, बेटा|Ghadi tez nahin thi, beta / मुझे बस, तेरे दस मिनट चाहिए थे|mujhe bas, tere das minute chahiye the
N .75 1.0 उस दिन मैंने|Us din maine / घड़ी को, एक घंटा आगे कर दिया|ghadi ko, ek ghanta aage kar diya
N .74 .3 आज किसी अपने को|Aaj kisi apne ko / अपने दस मिनट दे देना|apne das minute de dena''')
if __name__=='__main__':
    for n,(v,T) in F.items():
        L=[];C=[]
        for r in T.strip().split('\n'):
            w,sp,g,rest=r.split(' ',3);ps=rest.split(' / ');hi=[p.split('|')[0] for p in ps];assert all(p.count('|')==1 for p in ps),r
            s=''
            for i,h in enumerate(hi):s+=h+((' ' if h[-1] in '?!।' else ', ') if i<len(hi)-1 else ('' if h[-1] in '?!।' else '।'))
            L.append([w,float(sp),'hi',s,'a',float(g)]);C.append(ps)
        json.dump(dict(lead=1.0,tail=4.2,voices=v,lines=L),open(n+'.spec.json','w'),ensure_ascii=False);json.dump(C,open(n+'.cap.json','w'),ensure_ascii=False)
