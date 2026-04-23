from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404
from django.views import View
from django.utils.decorators import method_decorator
import json

from .models import Auteur, Livre, Emprunt


# ============================================================
# VUES FONCTIONNELLES POUR AUTEUR  (Partie 1 du TP)
# ============================================================

def liste_auteurs(request):
    """GET : Retourne la liste de tous les auteurs"""
    auteurs = Auteur.objects.all()
    data = [
        {
            'id': auteur.id,
            'nom': auteur.nom,
            'prenom': auteur.prenom,
            'date_naissance': auteur.date_naissance,
            'biographie': auteur.biographie
        }
        for auteur in auteurs
    ]
    return JsonResponse(data, safe=False)


def detail_auteur(request, id):
    """GET : Retourne les détails d'un auteur spécifique"""
    auteur = get_object_or_404(Auteur, id=id)
    data = {
        'id': auteur.id,
        'nom': auteur.nom,
        'prenom': auteur.prenom,
        'date_naissance': auteur.date_naissance,
        'biographie': auteur.biographie
    }
    return JsonResponse(data)


@csrf_exempt
def creer_auteur(request):
    """POST : Crée un nouvel auteur"""
    if request.method != 'POST':
        return JsonResponse({'erreur': 'Méthode non autorisée'}, status=405)

    try:
        data = json.loads(request.body)
        auteur = Auteur.objects.create(
            nom=data.get('nom'),
            prenom=data.get('prenom'),
            date_naissance=data.get('date_naissance'),
            biographie=data.get('biographie', '')
        )
        return JsonResponse({
            'id': auteur.id,
            'message': 'Auteur créé avec succès'
        }, status=201)
    except Exception as e:
        return JsonResponse({'erreur': str(e)}, status=400)


@csrf_exempt
def modifier_auteur(request, id):
    """PUT : Modifie un auteur existant"""
    if request.method != 'PUT':
        return JsonResponse({'erreur': 'Méthode non autorisée'}, status=405)

    auteur = get_object_or_404(Auteur, id=id)
    try:
        data = json.loads(request.body)
        auteur.nom = data.get('nom', auteur.nom)
        auteur.prenom = data.get('prenom', auteur.prenom)
        auteur.date_naissance = data.get('date_naissance', auteur.date_naissance)
        auteur.biographie = data.get('biographie', auteur.biographie)
        auteur.save()
        return JsonResponse({'message': 'Auteur modifié avec succès'})
    except Exception as e:
        return JsonResponse({'erreur': str(e)}, status=400)


@csrf_exempt
def supprimer_auteur(request, id):
    """DELETE : Supprime un auteur"""
    if request.method != 'DELETE':
        return JsonResponse({'erreur': 'Méthode non autorisée'}, status=405)

    auteur = get_object_or_404(Auteur, id=id)
    auteur.delete()
    return JsonResponse({'message': 'Auteur supprimé avec succès'}, status=204)


# ============================================================
# VUES CLASSES POUR LIVRE  (Partie 2 du TP)
# ============================================================

@method_decorator(csrf_exempt, name='dispatch')
class ListeLivresView(View):

    def get(self, request):
        """GET : Liste tous les livres"""
        livres = Livre.objects.all()
        data = [
            {
                'id': livre.id,
                'titre': livre.titre,
                'date_publication': livre.date_publication,
                'auteur_id': livre.auteur_id,
                'resume': livre.resume
            }
            for livre in livres
        ]
        return JsonResponse(data, safe=False)

    def post(self, request):
        """POST : Crée un nouveau livre"""
        try:
            data = json.loads(request.body)
            livre = Livre.objects.create(
                titre=data.get('titre'),
                date_publication=data.get('date_publication'),
                auteur_id=data.get('auteur_id'),
                resume=data.get('resume', '')
            )
            return JsonResponse({
                'id': livre.id,
                'message': 'Livre créé avec succès'
            }, status=201)
        except Exception as e:
            return JsonResponse({'erreur': str(e)}, status=400)


@method_decorator(csrf_exempt, name='dispatch')
class DetailLivreView(View):

    def get(self, request, id):
        """GET : Récupère un livre spécifique"""
        livre = get_object_or_404(Livre, id=id)
        data = {
            'id': livre.id,
            'titre': livre.titre,
            'date_publication': livre.date_publication,
            'auteur_id': livre.auteur_id,
            'auteur_nom': f"{livre.auteur.prenom} {livre.auteur.nom}",
            'resume': livre.resume
        }
        return JsonResponse(data)

    def put(self, request, id):
        """PUT : Modifie un livre"""
        livre = get_object_or_404(Livre, id=id)
        try:
            data = json.loads(request.body)
            livre.titre = data.get('titre', livre.titre)
            livre.date_publication = data.get('date_publication', livre.date_publication)
            livre.auteur_id = data.get('auteur_id', livre.auteur_id)
            livre.resume = data.get('resume', livre.resume)
            livre.save()
            return JsonResponse({'message': 'Livre modifié avec succès'})
        except Exception as e:
            return JsonResponse({'erreur': str(e)}, status=400)

    def delete(self, request, id):
        """DELETE : Supprime un livre"""
        livre = get_object_or_404(Livre, id=id)
        livre.delete()
        return JsonResponse({'message': 'Livre supprimé avec succès'}, status=204)


# ============================================================
# EXERCICE 1 : VUES FONCTIONNELLES POUR EMPRUNT
# ============================================================

def liste_emprunts(request):
    """GET : Retourne tous les emprunts"""
    emprunts = Emprunt.objects.select_related('livre', 'livre__auteur').all()
    data = [
        {
            'id': emprunt.id,
            'livre_id': emprunt.livre_id,
            'livre_titre': emprunt.livre.titre,
            'auteur': f"{emprunt.livre.auteur.prenom} {emprunt.livre.auteur.nom}",
            'nom_utilisateur': emprunt.nom_utilisateur,
            'date_emprunt': emprunt.date_emprunt,
            'date_retour_prevue': emprunt.date_retour_prevue,
            'date_retour_effective': emprunt.date_retour_effective,
            'retourne': emprunt.retourne
        }
        for emprunt in emprunts
    ]
    return JsonResponse(data, safe=False)


def detail_emprunt(request, id):
    """GET : Retourne un emprunt spécifique"""
    emprunt = get_object_or_404(Emprunt.objects.select_related('livre', 'livre__auteur'), id=id)
    data = {
        'id': emprunt.id,
        'livre_id': emprunt.livre_id,
        'livre_titre': emprunt.livre.titre,
        'auteur': f"{emprunt.livre.auteur.prenom} {emprunt.livre.auteur.nom}",
        'nom_utilisateur': emprunt.nom_utilisateur,
        'date_emprunt': emprunt.date_emprunt,
        'date_retour_prevue': emprunt.date_retour_prevue,
        'date_retour_effective': emprunt.date_retour_effective,
        'retourne': emprunt.retourne
    }
    return JsonResponse(data)


@csrf_exempt
def creer_emprunt(request):
    """POST : Crée un nouvel emprunt"""
    if request.method != 'POST':
        return JsonResponse({'erreur': 'Méthode non autorisée'}, status=405)

    try:
        data = json.loads(request.body)
        emprunt = Emprunt.objects.create(
            livre_id=data.get('livre_id'),
            nom_utilisateur=data.get('nom_utilisateur'),
            date_retour_prevue=data.get('date_retour_prevue'),
        )
        return JsonResponse({
            'id': emprunt.id,
            'message': 'Emprunt créé avec succès'
        }, status=201)
    except Exception as e:
        return JsonResponse({'erreur': str(e)}, status=400)


@csrf_exempt
def retourner_emprunt(request, id):
    """PUT : Marque un emprunt comme retourné"""
    if request.method != 'PUT':
        return JsonResponse({'erreur': 'Méthode non autorisée'}, status=405)

    emprunt = get_object_or_404(Emprunt, id=id)
    try:
        data = json.loads(request.body)
        emprunt.retourne = True
        emprunt.date_retour_effective = data.get('date_retour_effective', None)
        emprunt.save()
        return JsonResponse({'message': 'Emprunt marqué comme retourné avec succès'})
    except Exception as e:
        return JsonResponse({'erreur': str(e)}, status=400)


@csrf_exempt
def supprimer_emprunt(request, id):
    """DELETE : Supprime un emprunt"""
    if request.method != 'DELETE':
        return JsonResponse({'erreur': 'Méthode non autorisée'}, status=405)

    emprunt = get_object_or_404(Emprunt, id=id)
    emprunt.delete()
    return JsonResponse({'message': 'Emprunt supprimé avec succès'}, status=204)


# ============================================================
# EXERCICE 2 : VUES CLASSES POUR EMPRUNT
# ============================================================

@method_decorator(csrf_exempt, name='dispatch')
class ListeEmpruntsView(View):

    def get(self, request):
        emprunts = Emprunt.objects.select_related('livre', 'livre__auteur').all()

        data = [
            {
                'id': e.id,
                'livre_id': e.livre_id,
                'livre_titre': e.livre.titre,
                'nom_utilisateur': e.nom_utilisateur,
                'date_emprunt': e.date_emprunt,
                'retourne': e.retourne
            }
            for e in emprunts
        ]
        return JsonResponse(data, safe=False)

    def post(self, request):
        data = json.loads(request.body)

        emprunt = Emprunt.objects.create(
            livre_id=data.get('livre'),
            nom_utilisateur=data.get('nom_utilisateur'),
            date_retour_prevue=data.get('date_retour_prevue')
        )

        return JsonResponse({
            'id': emprunt.id,
            'message': 'Emprunt créé avec succès'
        }, status=201)


@method_decorator(csrf_exempt, name='dispatch')
class DetailEmpruntView(View):

    def get(self, request, id):
        e = get_object_or_404(Emprunt, id=id)

        return JsonResponse({
            'id': e.id,
            'livre_id': e.livre_id,
            'nom_utilisateur': e.nom_utilisateur,
            'retourne': e.retourne
        })

    def put(self, request, id):
        e = get_object_or_404(Emprunt, id=id)
        data = json.loads(request.body)

        e.retourne = True
        e.date_retour_effective = data.get('date_retour_effective')
        e.save()

        return JsonResponse({'message': 'Emprunt retourné avec succès'})

    def delete(self, request, id):
        e = get_object_or_404(Emprunt, id=id)
        e.delete()

        return JsonResponse({'message': 'Emprunt supprimé avec succès'})

# ============================================================
# EXERCICE 3 : ROUTES SUPPLÉMENTAIRES
# ============================================================
def livres_par_auteur(request, auteur_id):
    auteur = get_object_or_404(Auteur, id=auteur_id)

    livres = Livre.objects.filter(auteur_id=auteur_id)

    data = {
        "auteur": f"{auteur.prenom} {auteur.nom}",
        "livres": [
            {
                "id": l.id,
                "titre": l.titre,
                "date_publication": l.date_publication,
                "resume": l.resume
            }
            for l in livres
        ]
    }

    return JsonResponse(data)

def emprunts_par_utilisateur(request, nom):
    emprunts = Emprunt.objects.filter(nom_utilisateur__icontains=nom).select_related('livre', 'livre__auteur')

    data = {
        "utilisateur": nom,
        "emprunts": [
            {
                "id": e.id,
                "livre_titre": e.livre.titre,
                "auteur": f"{e.livre.auteur.prenom} {e.livre.auteur.nom}",
                "date_emprunt": e.date_emprunt,
                "retourne": e.retourne
            }
            for e in emprunts
        ]
    }

    return JsonResponse(data)

from django.shortcuts import render

def home(request):
    return render(request, "bib/home.html")

def auteurs_page(request):
    return render(request, "bib/auteurs.html")

def livres_page(request):
    return render(request, "bib/livres.html")

def emprunts_page(request):
    return render(request, "bib/emprunts.html")

def livre_detail_page(request, id):
    return render(request, "bib/livre_detail.html")