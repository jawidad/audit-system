from django.contrib.auth.models import User
from audit.models import Formateur

def generate_username(nom):
    return (
        nom.lower()
        .replace(" ", "_")
        .replace("'", "")
    )

for formateur in Formateur.objects.all():

    username = generate_username(formateur.nom)

    # Vérifier si user existe déjà
    user, created = User.objects.get_or_create(
        username=username,
        defaults={
            "email": f"{username}@ofppt.ma"
        }
    )

    if created:
        user.set_password("12345678")
        user.save()
        print("User créé :", username)
    else:
        print("Existe déjà :", username)

    # 🔗 Lier formateur → user
    formateur.user = user
    formateur.save()

print("Tous les formateurs sont liés aux utilisateurs !")