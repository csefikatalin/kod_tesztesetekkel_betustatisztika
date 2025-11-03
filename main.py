import feladatok

""" print(feladatok.egyedi_betuk("sikerült"))
print(feladatok.egyedi_betuk("Szép az élet!"))
print(feladatok.egyedi_betuk("Helló világ!"))
print(feladatok.egyedi_betuk("Python 3.12"))
print(feladatok.egyedi_betuk("Árvíztűrő tükörfúrógép"))


print(feladatok.betuk_szama("sikerült"))
print(feladatok.betuk_szama("Szép az élet!"))
print(feladatok.betuk_szama("Helló világ!"))
print(feladatok.betuk_szama("Python 3.12"))
print(feladatok.betuk_szama("Árvíztűrő tükörfúrógép")) """

szoveg="Diligenter frequentáltam iskoláim egykoron, secundába ponált mégis sok szamár professorom. A poesisból is ebbe estem inter alia; absurdum pedig, de nagy, hogy ennek kelljen állnia."
szoveg="Talpra magyar, hí a haza! Itt az idő, most vagy soha! Rabok legyünk vagy szabadok? Ez a kérdés, válasszatok! — A magyarok istenére esküszünk, esküszünk, hogy rabok tovább nem leszünk! Esküszünk, esküszünk, hogy rabok tovább nem leszünk!Sehonnai bitang ember, ki most, ha kell, halni nem mer, kinek drágább rongy élete, mint a haza becsülete. — A magyarok istenére esküszünk, esküszünk, hogy rabok tovább nem leszünk! Esküszünk, esküszünk, hogy rabok tovább nem leszünk!"
szoveg="Lorem ipsum dolor sit amet, consectetur adipiscing elit. Aliquam in mollis mauris. Suspendisse tellus urna, dictum nec efficitur vel, ornare scelerisque magna. Sed viverra arcu et metus tempor, sed suscipit libero tempus. Phasellus sit amet vulputate tellus, sed tempus tortor. Vivamus varius rutrum augue ac vulputate. Morbi ut leo ac lectus rutrum porta. In aliquam lectus laoreet metus pretium, in pharetra ipsum pellentesque. Pellentesque egestas justo sed nulla iaculis, at ultrices sem porta. Nulla lacinia eros vitae congue scelerisque. Integer egestas viverra eros, ac ornare est ullamcorper et. Nam venenatis diam diam, a commodo nisi pretium ac. Integer scelerisque ornare commodo. Suspendisse eget elementum enim. Curabitur laoreet libero vitae velit mollis, ut sollicitudin neque feugiat."


mszoveg="Réges-régen, valamikor az ősidőkben, de legalábbis múlt péntek előtt, Micimackó egy erdőben élt, saját kunyhójában, Kovács János név alatt. - Egy napon, mikor kint sétált az erdőben, egy tisztásra ért, és a tisztás közepén állt egy jókora tölgy, és a tölgy koronájából hangos döngicsélés és zümmögés ütötte meg a fülét. Micimackó letelepedett a fa alá; mancsai közé fogta a fejét, és gondolkozni kezdett. Így kezdte: Ez a döngicsélés jelent valamit. Olyan nincs, hogy csak döngicsélés van meg zümmögés, és az nem jelent semmit. Ha döngicsélés van meg zümmögés, akkor ez azt jelenti, hogy valaki vagy valami döngicsél, illetve zümmög, és amennyire az én műveltségem futja, az egyetlen elképzelhető ok, ami valakit döngicsélésre, illetve zümmögésre indíthat, abban a tényben leli magyarázatát, hogy az illető egy méhecske."
aszoveg="Once upon a time, a very long time ago now, about last Friday, Winnie-the-Pooh lived in a forest all by himself under the name of Sanders.One day when he was out walking, he came to an open place in the middle of the forest, and in the middle of this place was a large oak-tree, and, from the top of the tree, there came a loud buzzing-noise. Winnie-the-Pooh sat down at the foot of the tree, put his head between his paws, and began to think. First of all he said to himself: That buzzing-noise means something. You don’t get a buzzing-noise like that, just buzzing and buzzing, without its meaning something. If there’s a buzzing-noise, somebody’s making a buzzing-noise, and the only reason for making a buzzing-noise that I know of is because you’re a bee."
nszoveg="Es war einmal, vor sehr langer Zeit, ungefähr am vergangenen Freitag, da lebte Winnie-Puuh ganz allein in einem Wald und hieß Sanders. Als er eines Tages spazieren ging, kam er an einen offenen Platz mitten im Wald, und in der Mitte dieses Platzes stand eine große Eiche, und aus der Spitze des Baumes kam ein lautes Brummen.Winnie-Puuh  setzte sich an den Fuß des Baumes, steckte den Kopf zwischen die Pfoten und begann zu überlegen.Zuerst sagte er zu sich selbst: “Dieses Brummen bedeutet etwas. Es gibt kein solches Summen, das nur summt und brummt, ohne dass es etwas bedeutet. Wenn es brummt, macht jemand ein Brummgeräusch, und der einzige Grund für ein Brummgeräusch, den ich kenne, ist, dass du eine Biene bist.”"

print(" *******************              Magyarul              *************************** ")
szovegem_dict=feladatok.betuk_szama_dict(mszoveg)
# v_list=feladatok.kerdes()
feladatok.diagram_rajzolas(szovegem_dict,["db","no"])
print()
print(" *******************              Angolul               *************************** ")
szovegem_dict=feladatok.betuk_szama_dict(aszoveg)
# v_list=feladatok.kerdes()
feladatok.diagram_rajzolas(szovegem_dict,["db","no"])
print()
print(" *******************              Németül               *************************** ")
szovegem_dict=feladatok.betuk_szama_dict(nszoveg)
# v_list=feladatok.kerdes()
feladatok.diagram_rajzolas(szovegem_dict,["db","no"])
print()