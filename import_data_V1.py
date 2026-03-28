from audit.models import Groupe, Module, Filiere, Formateur

data = [

("IDOCS201","Méthodologies des tests d’intrusions","NADIFI ZINEB"),
("ID106","Métier et formation en infrastructure digital","NADIFI ZINEB"),
("IDOCS201","Fondamentaux de la cybersécurité","NADIFI ZINEB"),
("IDOCS201","Stratégies de gestion des risques","NADIFI ZINEB"),
("IDOSR201","Sécurité d'une infrastructure digitale","NADIFI ZINEB"),
("IDOSR202","Sécurité d'une infrastructure digitale","NADIFI ZINEB"),
("IDOSR203","Sécurité d'une infrastructure digitale","NADIFI ZINEB"),
("IDOSR204","Sécurité d'une infrastructure digitale","NADIFI ZINEB"),
("IDOSR203","Suivi de la mise en place d’un projet d’infrastructure digitale","NADIFI ZINEB"),
("IDOSR204","Suivi de la mise en place d’un projet d’infrastructure digitale","NADIFI ZINEB"),
("ID101","Fonctionnement du système d'exploitation","NADIFI ZINEB"),
("ID103","Fonctionnement du système d'exploitation ","NADIFI ZINEB"),
("ID101","Sécurité des systèmes d'information","NADIFI ZINEB"),
("ID102","Sécurité des systèmes d'information","NADIFI ZINEB"),
("ID106","Sécurité des systèmes d'information","NADIFI ZINEB"),

]

for groupe_nom, module_nom, formateur_nom in data:

    # Nettoyage
    formateur_nom = formateur_nom.strip()

    # Filière
    filiere_code = groupe_nom[:2]
    filiere, _ = Filiere.objects.get_or_create(nom=filiere_code)

    # Groupe
    groupe, _ = Groupe.objects.get_or_create(
        nom=groupe_nom,
        defaults={"filiere": filiere}
    )

    # formateur
    formateur_obj, created = Formateur.objects.get_or_create(nom=formateur_nom)

    #Module 
    Module.objects.create(
        nom=module_nom,
        groupe=groupe,
        formateur=formateur_obj
    )
 

print("Import terminé avec succès !")