
# class Q:
#     def __init__(self,q,a):
#         self.q =q
#         self.a =a

class Comment:
    def __init__(self,full,gaped,answers):
        self.full=full
        self.gaped=gaped
        self.answers=answers

class Slide:
    def __init__(self,disease,organ,lesion,path, comment):
        self.disease=disease
        self.lesion= lesion
        self.organ=organ
        self.comment=comment
        self.path=path
tigerComment=Comment('Small greyish foci of irregular size which give myocardium its stripped appearance (myocarditis aphthosa, Tiger heart) in malignant form.',
                     'Small ..... foci of ...... size which give myocardium its ..... appearance (...... , ..... heart) in ..... form.',
                     ['greyish','irregular','stripped','myocarditis aphthosa','tiger','malignant'])

fmd3=Slide('fmd',"heart", ['tigriod heart', 'tiger heart'],'./imgs4/fmd3.png',tigerComment)
fmd3=Slide('fmd',"heart", ['tigriod heart', 'tiger heart'],'./imgs4/fmd3.png',tigerComment)
fmd3=Slide('fmd',"heart", ['tigriod heart', 'tiger heart'],'./imgs4/fmd3.png',tigerComment)

sec1=[
        fmd3
]
secs={
        'sec1(FMD, BVS, VS)':sec1
}



# necroticErossiveStomatitisOralMucosaHE=  Slide("necrotic(erossive) stomatitis"
#                                                 , "he"
#                                                 ,"oral mucosa",
#                                                "not yet",
#               "./imgs/necroticErossiveStomatitisOralMucosaHE.jpg")


# necroticErossiveStomatitisOralMucosaHE2=  Slide("necrotic(erossive) stomatitis"
#                                                 , "he"
#                                                 ,"oral mucosa",
#                                                "not yet",
#               "./imgs/necroticErossiveStomatitisOralMucosaHE2.jpg")

# necroticErossiveStomatitisOralMucosaHE3=  Slide("necrotic(erossive) stomatitis"
#                                                 , "he"
#                                                 ,"oral mucosa",
#                                                "not yet",
#               "./imgs/necroticErossiveStomatitisOralMucosaHE3.jpg")


# ulcerativeStomatitisOralMucosaHE=  Slide("ulcerative stomatitis"
#                                                 , "he"
#                                                 ,"oral mucosa",
#                                                "not yet",
#               "./imgs/ulcerativeStomatitisOralMucosaHE.jpg")


# ulcerativeStomatitisOralMucosaHE2=  Slide("ulcerative stomatitis"
#                                                 , "he"
#                                                 ,"oral mucosa",
#                                                "not yet",
#               "./imgs/ulcerativeStomatitisOralMucosaHE2.jpg")
# ulcerativeStomatitisOralMucosaHE3=  Slide("ulcerative stomatitis"
#                                                 , "he"
#                                                 ,"oral mucosa",
#                                                "not yet",
#               "./imgs/ulcerativeStomatitisOralMucosaHE3.jpg")
# ulcerativeStomatitisOralMucosaHE4=  Slide("ulcerative stomatitis"
#                                                 , "he"
#                                                 ,"oral mucosa",
#                                                "not yet",
#               "./imgs/ulcerativeStomatitisOralMucosaHE4.jpg")

# acuteFascioliasisLiverHE=  Slide("acute fascioliasis","liver","he",

#                                                "not yet",
#               "./imgs/acuteLiverFascioliasisLiverHE.jpg")


# acuteFascioliasisLiverHE2=  Slide("acute fascioliasis","liver","he",

#                                                "not yet",
#               "./imgs/acuteLiverFascioliasisLiverHE2.jpg")




# acuteToxicHepatitisLiverHE=  Slide("acute toxic hepatitis","liver","he",

#                                                "not yet",
#               "./imgs/acuteToxicHepatitisLiverHE.jpg")


# acuteToxicHepatitisLiverHE2=  Slide("acute toxic hepatitis","liver","he",

#                                                "not yet",
#               "./imgs/acuteToxicHepatitisLiverHE.jpg")
# acuteToxicHepatitisLiverHE3=  Slide("acute toxic hepatitis","liver","he",

#                                                "not yet",
#               "./imgs/acuteToxicHepatitisLiverHE3.jpg")


# hypertrophicCirrhosisLiverHE= Slide("hypertrophic cirrhosis","liver","he",

#                                                "not yet",
#               "./imgs/hypertrophicCirrhosisLiverHE.jpg")

# hypertrophicCirrhosisLiverMassonTricrome= Slide("hypertrophic cirrhosis","liver"
#                                                 ,"masson tricrome",

#                                                "not yet",
#               "./imgs/hypertrophicCirrhosisLiverMassonTricrome.jpg")

# hypertrophicCirrhosisLiverMassonTricrome2= Slide("hypertrophic cirrhosis","liver"
#                                                 ,"masson tricrome",

#                                                "not yet",
#               "./imgs/hypertrophicCirrhosisLiverMassonTricrome2.jpg")



# biliaryCirrhosisLiverHE= Slide("biliary cirrhosis","liver","he",

#                                                "not yet",
#               "./imgs/biliaryCirrhosisLiverHE.jpg")


# biliaryCirrhosisLiverHE2= Slide("biliary cirrhosis","liver","he",

#                                                "not yet",
#               "./imgs/biliaryCirrhosisLiverHE2.jpg")


# biliaryCirrhosisLiverTrichromeStain= Slide("biliary cirrhosis"
#                                             ,"liver"
#                                             ,"trichrome stain"
#                                             ,"not yet",
#               "./imgs/biliaryCirrhosisLiverTrichromeStain.jpg")

# biliaryCirrhosisLiverTrichromeStain2= Slide("biliary cirrhosis"
#                                             ,"liver"
#                                             ,"trichrome stain"
#                                             ,"not yet",
#               "./imgs/biliaryCirrhosisLiverTrichromeStain2.jpg")


# emphysemaLungHE= Slide("emphysema"
#                                             ,"lung"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/emphysemaLungHE.jpg")


# atelectasisLungHE= Slide("atelectasis"
#                                             ,"lung"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/atelectasisLungHE.jpg")


# lymphocyticTracheitisTracheaHE= Slide("lymphocytic tracheitis"
#                                             ,"trachea"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/lymphocyticTracheitisTracheaHE.jpg")



# lymphocyticTracheitisTracheaHE2= Slide("lymphocytic tracheitis"
#                                             ,"trachea"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/lymphocyticTracheitisTracheaHE2.jpg")



# chronicCatarrhalBronchitisLungHE= Slide("chronic catarrhal bronchitis"
#                                             ,"lung"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/chronicCatarrhalBronchitisLungHE.jpg")



# chronicCatarrhalBronchitisLungHE2= Slide("chronic catarrhal bronchitis"
#                                             ,"lung"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/chronicCatarrhalBronchitisLungHE2.jpg")



# hydatidCystLungHE= Slide("chronic catarrhal bronchitis"
#                                             ,"lung"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/hydatidCystLungHE.jpg")



# hydatidCystLungHE2= Slide("chronic catarrhal bronchitis"
#                                             ,"lung"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/hydatidCystLungHE2.jpg")



# fibrinousPneumoniaLungHE= Slide("fibrinous pneumonia"
#                                             ,"lung"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/fibrinousPneumoniaLungHE.jpg")



# fibrinousPneumoniaLungHE2= Slide("fibrinous pneumonia"
#                                             ,"lung"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/fibrinousPneumoniaLungHE2.jpg")


# fibrinousPneumoniaLungHE3= Slide("fibrinous pneumonia"
#                                             ,"lung"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/fibrinousPneumoniaLungHE3.jpg")



# interstitialPneumoniaLungHE= Slide("interstitial pneumonia"
#                                             ,"lung"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/interstitialPneumoniaLungHE.jpg")



# interstitialPneumoniaLungHE2= Slide("interstitial pneumonia"
#                                             ,"lung"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/interstitialPneumoniaLungHE2.jpg")



# mycoticPneumoniaLungHE= Slide("mycotic pneumonia"
#                                             ,"lung"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/mycoticPneumoniaLungHE.jpg")


# mycoticPneumoniaLungMethenamineSilver= Slide("mycotic pneumonia"
#                                             ,"lung"
#                                             ,"methenamine silver"
#                                             ,"not yet",
#               "./imgs/mycoticPneumoniaLungMethenamineSilver.jpg")


# pulmonaryAdenomatosisLungHE= Slide("pulmonary adenomatosis"
#                                             ,"lung"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/pulmonaryAdenomatosisLungHE.jpg")


# pulmonaryAdenomatosisLungHE2= Slide("pulmonary adenomatosis"
#                                             ,"lung"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/pulmonaryAdenomatosisLungHE2.jpg")



# chronicNeuronalDegenerationBrainHE= Slide("chronic neuronal degeneration"
#                                             ,"brain"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/chronicNeuronalDegenerationBrainHE.jpg")



# chronicNeuronalDegenerationBrainHE2= Slide("chronic neuronal degeneration"
#                                             ,"brain"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/chronicNeuronalDegenerationBrainHE2.jpg")




# perivascularCuffingBrainBVHE= Slide("perivascular cuffing"
#                                             ,"brain(blood vessel)"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/perivascularCuffingBrainBVHE.jpg")



# perivascularCuffingBrainBVHE2= Slide("perivascular cuffing"
#                                             ,"brain(blood vessel)"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/perivascularCuffingBrainBVHE2.jpg")

# perivascularCuffingBrainBVHE3= Slide("perivascular cuffing"
#                                             ,"brain(blood vessel)"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/perivascularCuffingBrainBVHE3.jpg")



# suppurativeMeningitisBrainMeningesHE= Slide("suppurative meningitis"
#                                             ,"brain(meninges)"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/suppurativeMeningitisBrainMeningesHE.jpg")



# lymphocyticMyocarditisHeartHE= Slide("lymphocytic myocarditis"
#                                             ,"heart"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/lymphocyticMyocarditisHeartHE.jpg")


# lymphocyticMyocarditisHeartHE2= Slide("lymphocytic myocarditis"
#                                             ,"heart"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/lymphocyticMyocarditisHeartHE2.jpg")



# sarcosporidiosisHeartHE= Slide("sarcosporidiosis"
#                                             ,"heart"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/sarcosporidiosisHeartHE.jpg")

# sarcosporidiosisHeartHE2= Slide("sarcosporidiosis"
#                                             ,"heart"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/sarcosporidiosisHeartHE2.jpg")


# sarcosporidiosisHeartHE3= Slide("sarcosporidiosis"
#                                             ,"heart"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/sarcosporidiosisHeartHE3.jpg")


# traumaticPericarditisHeartPCHE= Slide("traumatic pericarditis"
#                                             ,"heart(pericardium)"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/traumaticPericarditisHeartPCHE.jpg")



# traumaticPericarditisHeartPCHE2= Slide("traumatic pericarditis"
#                                             ,"heart(pericardium)"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/traumaticPericarditisHeartPCHE2.jpg")

# traumaticPericarditisHeartPCHE3= Slide("traumatic pericarditis"
#                                             ,"heart(pericardium)"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/traumaticPericarditisHeartPCHE3.jpg")
# traumaticPericarditisHeartPCHE4= Slide("traumatic pericarditis"
#                                             ,"heart(pericardium)"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/traumaticPericarditisHeartPCHE4.jpg")


# acuteDiffuseGlomerulonephritisKidneyHE= Slide("acute diffuse glomerulonephritis"
#                                             ,"kidney"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/acuteDiffuseGlomerulonephritisKidneyHE.jpg")

# acuteDiffuseGlomerulonephritisKidneyHE2= Slide("acute diffuse glomerulonephritis"
#                                             ,"kidney"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/acuteDiffuseGlomerulonephritisKidneyHE2.jpg")


# acuteDiffuseGlomerulonephritisKidneyHE3= Slide("acute diffuse glomerulonephritis"
#                                             ,"kidney"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/acuteDiffuseGlomerulonephritisKidneyHE3.jpg")


# acuteFocalInterstitialNephritisKidneyHE= Slide("acute focal interstitial nephritis"
#                                             ,"kidney"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/acuteFocalInterstitialNephritisKidneyHE.jpg")



# acuteFocalInterstitialNephritisKidneyHE2= Slide("acute focal interstitial nephritis"
#                                             ,"kidney"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/acuteFocalInterstitialNephritisKidneyHE2.jpg")


# acuteFocalInterstitialNephritisKidneyHE3= Slide("acute focal interstitial nephritis"
#                                             ,"kidney"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/acuteFocalInterstitialNephritisKidneyHE3.jpg")


# acuteFocalInterstitialNephritisKidneyHE4= Slide("acute focal interstitial nephritis"
#                                             ,"kidney"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/acuteFocalInterstitialNephritisKidneyHE4.jpg")


# acuteFocalInterstitialNephritisKidneyHE5= Slide("acute focal interstitial nephritis"
#                                             ,"kidney"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/acuteFocalInterstitialNephritisKidneyHE5.jpg")


# chronicDiffuseInterstitialNephritisKidneyCrossmanStain= Slide("chronic diffuse interstitial nephritis"
#                                             ,"kidney"
#                                             ,"crossman stain"
#                                             ,"not yet",
#               "./imgs/chronicDiffuseInterstitialNephritisKidneyCrossmanStain.jpg")


# chronicDiffuseInterstitialNephritisKidneyCrossmanStain2= Slide("chronic diffuse interstitial nephritis"
#                                             ,"kidney"
#                                             ,"crossman stain"
#                                             ,"not yet",
#               "./imgs/chronicDiffuseInterstitialNephritisKidneyCrossmanStain2.jpg")

# chronicDiffuseInterstitialNephritisKidneyCrossmanStain3= Slide("chronic diffuse interstitial nephritis"
#                                             ,"kidney"
#                                             ,"crossman stain"
#                                             ,"not yet",
#               "./imgs/chronicDiffuseInterstitialNephritisKidneyCrossmanStain3.jpg")

# chronicDiffuseInterstitialNephritisKidneyCrossmanStain4= Slide("chronic diffuse interstitial nephritis"
#                                             ,"kidney"
#                                             ,"crossman stain"
#                                             ,"not yet",
#               "./imgs/chronicDiffuseInterstitialNephritisKidneyCrossmanStain4.jpg")


# chronicDiffuseInterstitialNephritisKidneyHE= Slide("chronic diffuse interstitial nephritis"
#                                             ,"kidney"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/chronicDiffuseInterstitialNephritisKidneyHE.jpg")




# chronicDiffuseInterstitialNephritisKidneyHE2= Slide("chronic diffuse interstitial nephritis"
#                                             ,"kidney"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/chronicDiffuseInterstitialNephritisKidneyHE2.jpg")
# chronicDiffuseInterstitialNephritisKidneyHE3= Slide("chronic diffuse interstitial nephritis"
#                                             ,"kidney"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/chronicDiffuseInterstitialNephritisKidneyHE3.jpg")
# chronicDiffuseInterstitialNephritisKidneyHE4= Slide("chronic diffuse interstitial nephritis"
#                                             ,"kidney"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/chronicDiffuseInterstitialNephritisKidneyHE4.jpg")


# hydronephrosisKidneyHE= Slide("hydronephrosis"
#                                             ,"kidney"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/hydronephrosisKidneyHE.jpg")


# hydronephrosisKidneyHE2= Slide("hydronephrosis"
#                                             ,"kidney"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/hydronephrosisKidneyHE2.jpg")



# suppurativeNephritisKidneyHE= Slide("suppurative nephritis"
#                                             ,"kidney"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/suppurativeNephritisKidneyHE.jpg")



# suppurativeNephritisKidneyHE2= Slide("suppurative nephritis"
#                                             ,"kidney"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/suppurativeNephritisKidneyHE2.jpg")


# chronicSuppurativeOrchitisTestesHE= Slide("chronic suppurative orchitis"
#                                             ,"testes"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/chronicSuppurativeOrchitisTestesHE.jpg")

# chronicSuppurativeOrchitisTestesHE2= Slide("chronic suppurative orchitis"
#                                             ,"testes"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/chronicSuppurativeOrchitisTestesHE2.jpg")


# chronicSuppurativeOrchitisTestesHE3= Slide("chronic suppurative orchitis"
#                                             ,"testes"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/chronicSuppurativeOrchitisTestesHE3.jpg")

# chronicSuppurativeOrchitisTestesHE4= Slide("chronic suppurative orchitis"
#                                             ,"testes"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/chronicSuppurativeOrchitisTestesHE4.jpg")


# cryptorchidismTestesHE= Slide("cryptorchidism"
#                                             ,"testes"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/cryptorchidismTestesHE.jpg")



# cryptorchidismTestesHE2= Slide("cryptorchidism"
#                                             ,"testes"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/cryptorchidismTestesHE2.jpg")
# cryptorchidismTestesHE3= Slide("cryptorchidism"
#                                             ,"testes"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/cryptorchidismTestesHE3.jpg")



# testicularDegenerationTestesHE= Slide("testicular degeneration"
#                                             ,"testes"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/testicularDegenerationTestesHE.jpg")



# testicularDegenerationTestesHE2= Slide("testicular degeneration"
#                                             ,"testes"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/testicularDegenerationTestesHE2.jpg")


# testicularDegenerationTestesHE3= Slide("testicular degeneration"
#                                             ,"testes"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/testicularDegenerationTestesHE3.jpg")


# adenomyosisEndometriosisUterusHE= Slide("adenomyosis endometriosis"
#                                             ,"uterus"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/AdenomyosisEndometriosisUterusHE.jpg")

# adenomyosisEndometriosisUterusHE2= Slide("adenomyosis endometriosis"
#                                             ,"uterus"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/AdenomyosisEndometriosisUterusHE2.jpg")

# adenomyosisEndometriosisUterusHE3= Slide("adenomyosis endometriosis"
#                                             ,"uterus"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/AdenomyosisEndometriosisUterusHE3.jpg")


# adenomyosisEndometriosisUterusHE4= Slide("adenomyosis endometriosis"
#                                             ,"uterus"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/AdenomyosisEndometriosisUterusHE4.jpg")


# chronicLymphocyticEndometritisUterusHE= Slide("chronic lymphocytic endometritis"
#                                             ,"uterus"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/chronicLymphocyticEndometritisUterusHE.jpg")


# chronicLymphocyticEndometritisUterusHE2= Slide("chronic lymphocytic endometritis"
#                                             ,"uterus"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/chronicLymphocyticEndometritisUterusHE2.jpg")


# granulosaCellTumorOvaryHE= Slide("granulosa cell tumor"
#                                             ,"ovary"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/granulosaCellTumorOvaryHE.jpg")



# granulosaCellTumorOvaryHE2= Slide("granulosa cell tumor"
#                                             ,"ovary"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/granulosaCellTumorOvaryHE2.jpg")
# granulosaCellTumorOvaryHE3= Slide("granulosa cell tumor"
#                                             ,"ovary"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/granulosaCellTumorOvaryHE3.jpg")



# ovarianFollicularCystOvaryHE= Slide("ovarian follicular cyst"
#                                             ,"ovary"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/ovarianFollicularCystOvaryHE.jpg")



# ovarianFollicularCystOvaryHE2= Slide("ovarian follicular cyst"
#                                             ,"ovary"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/ovarianFollicularCystOvaryHE2.jpg")



# ovarianFollicularCystOvaryHE3= Slide("ovarian follicular cyst"
#                                             ,"ovary"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/ovarianFollicularCystOvaryHE3.jpg")



# pyometraUterusHE= Slide("pyometra"
#                                             ,"uterus"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/pyometraUterusHE.jpg")


# pyometraUterusHE2= Slide("pyometra"
#                                             ,"uterus"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/pyometraUterusHE2.jpg")


# acuteMastitisMammaryGlandHE= Slide("acute mastitis"
#                                             ,"mammary gland"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/acuteMastitisMammaryGlandHE.jpg")

# acuteMastitisMammaryGlandHE2= Slide("acute mastitis"
#                                             ,"mammary gland"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/acuteMastitisMammaryGlandHE2.jpg")
# acuteMastitisMammaryGlandHE3= Slide("acute mastitis"
#                                             ,"mammary gland"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/acuteMastitisMammaryGlandHE3.jpg")
# acuteMastitisMammaryGlandHE4= Slide("acute mastitis"
#                                             ,"mammary gland"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/acuteMastitisMammaryGlandHE4.jpg")

# chronicMastitisMammaryGlandHE= Slide("chronic mastitis"
#                                             ,"mammary gland"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/chronicMastitisMammaryGlandHE.jpg")

# chronicMastitisMammaryGlandHE2= Slide("chronic mastitis"
#                                             ,"mammary gland"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/chronicMastitisMammaryGlandHE2.jpg")
# chronicMastitisMammaryGlandHE3= Slide("chronic mastitis"
#                                             ,"mammary gland"
#                                             ,"he"
#                                             ,"not yet",
#               "./imgs/chronicMastitisMammaryGlandHE3.jpg")
# sec1= [
#         necroticErossiveStomatitisOralMucosaHE,
#         necroticErossiveStomatitisOralMucosaHE2,
#         necroticErossiveStomatitisOralMucosaHE3,
#         ulcerativeStomatitisOralMucosaHE,
#         ulcerativeStomatitisOralMucosaHE2,
#         ulcerativeStomatitisOralMucosaHE3,
#         ulcerativeStomatitisOralMucosaHE4,
#         acuteFascioliasisLiverHE,
#         acuteFascioliasisLiverHE2,
#         ]

# sec2 = [
#         acuteToxicHepatitisLiverHE,
#         acuteToxicHepatitisLiverHE2,
#         acuteToxicHepatitisLiverHE3,
#         hypertrophicCirrhosisLiverHE,
#         hypertrophicCirrhosisLiverMassonTricrome,
#         hypertrophicCirrhosisLiverMassonTricrome2,
#         biliaryCirrhosisLiverHE,
#         biliaryCirrhosisLiverHE2,
#         biliaryCirrhosisLiverTrichromeStain,
#         biliaryCirrhosisLiverTrichromeStain2
#         ]

# sec3 = [
#         emphysemaLungHE,
#         atelectasisLungHE,
#         lymphocyticTracheitisTracheaHE,
#         lymphocyticTracheitisTracheaHE2,
#         chronicCatarrhalBronchitisLungHE,
#         chronicCatarrhalBronchitisLungHE2,
#         hydatidCystLungHE,
#         hydatidCystLungHE2
#         ]

# sec4 = [
#         fibrinousPneumoniaLungHE,
#         fibrinousPneumoniaLungHE2,
#         fibrinousPneumoniaLungHE3,
#         interstitialPneumoniaLungHE,
#         interstitialPneumoniaLungHE2,
#         mycoticPneumoniaLungHE,
#         mycoticPneumoniaLungMethenamineSilver,
#         pulmonaryAdenomatosisLungHE,
#         pulmonaryAdenomatosisLungHE2
# ]

# sec5= [
#         chronicNeuronalDegenerationBrainHE,
#         chronicNeuronalDegenerationBrainHE2,
#         perivascularCuffingBrainBVHE,
#         perivascularCuffingBrainBVHE2,
#         perivascularCuffingBrainBVHE3,
#         suppurativeMeningitisBrainMeningesHE
# ]

# sec6 = [
#         lymphocyticMyocarditisHeartHE,
#         lymphocyticMyocarditisHeartHE2,
#         sarcosporidiosisHeartHE,
#         sarcosporidiosisHeartHE2,
#         sarcosporidiosisHeartHE3,
#         traumaticPericarditisHeartPCHE,
#         traumaticPericarditisHeartPCHE2,
#         traumaticPericarditisHeartPCHE3,
#         traumaticPericarditisHeartPCHE4
# ]

# sec7 =[
#         acuteDiffuseGlomerulonephritisKidneyHE,
#         acuteDiffuseGlomerulonephritisKidneyHE2,
#         acuteDiffuseGlomerulonephritisKidneyHE3,
#         acuteFocalInterstitialNephritisKidneyHE,
#         acuteFocalInterstitialNephritisKidneyHE2,
#         acuteFocalInterstitialNephritisKidneyHE3,
#         acuteFocalInterstitialNephritisKidneyHE4,
#         acuteFocalInterstitialNephritisKidneyHE5,
#         chronicDiffuseInterstitialNephritisKidneyCrossmanStain,
#         chronicDiffuseInterstitialNephritisKidneyCrossmanStain2,
#         chronicDiffuseInterstitialNephritisKidneyCrossmanStain3,
#         chronicDiffuseInterstitialNephritisKidneyCrossmanStain4,
#         chronicDiffuseInterstitialNephritisKidneyHE,
#         chronicDiffuseInterstitialNephritisKidneyHE2,
#         chronicDiffuseInterstitialNephritisKidneyHE3,
#         chronicDiffuseInterstitialNephritisKidneyHE4,
#         hydronephrosisKidneyHE,
#         hydronephrosisKidneyHE2,
#         suppurativeNephritisKidneyHE,
#         suppurativeNephritisKidneyHE2
# ]
# sec8 = [
#         chronicSuppurativeOrchitisTestesHE,
#         chronicSuppurativeOrchitisTestesHE2,
#         chronicSuppurativeOrchitisTestesHE3,
#         chronicSuppurativeOrchitisTestesHE4,
#         cryptorchidismTestesHE,
#         cryptorchidismTestesHE2,
#         cryptorchidismTestesHE3,
#         testicularDegenerationTestesHE,
#         testicularDegenerationTestesHE2,
#         testicularDegenerationTestesHE3
# ]
# sec9 = [
#         adenomyosisEndometriosisUterusHE,
#         adenomyosisEndometriosisUterusHE2,
#         adenomyosisEndometriosisUterusHE3,
#         adenomyosisEndometriosisUterusHE4,
#         chronicLymphocyticEndometritisUterusHE,
#         chronicLymphocyticEndometritisUterusHE2,
#         granulosaCellTumorOvaryHE,
#         granulosaCellTumorOvaryHE2,
#         granulosaCellTumorOvaryHE3,
#         ovarianFollicularCystOvaryHE,
#         ovarianFollicularCystOvaryHE2,
#         ovarianFollicularCystOvaryHE3,
#         pyometraUterusHE,
#         pyometraUterusHE2
# ]
# sec10 = [
#         acuteMastitisMammaryGlandHE,
#         acuteMastitisMammaryGlandHE2,
#         acuteMastitisMammaryGlandHE3,
#         acuteMastitisMammaryGlandHE4,
#         chronicMastitisMammaryGlandHE,
#         chronicMastitisMammaryGlandHE2,
#         chronicMastitisMammaryGlandHE3
# ]

# secs = {

#         "sec1(digestive)": sec1,
#         "sec2(digestive)":sec2,
#         "sec3(respiratory)":sec3,
#         "sec4(respiratory)":sec4,
#         "sec5(nervous)":sec5,
#         "sec6(CVS)":sec6,
#         "sec7(urinary)":sec7,
#         "sec8(male)":sec8,
#         "sec9(female)":sec9,
#         "sec10(female)":sec10
        
                
#         }
