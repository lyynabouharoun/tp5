from django.urls import path
from . import views

urlpatterns = [

    # =========================
    # AUTEURS
    # =========================
    path('auteurs/', views.liste_auteurs),
    path('auteurs/creer/', views.creer_auteur),
    path('auteurs/<int:id>/', views.detail_auteur),
    path('auteurs/<int:id>/modifier/', views.modifier_auteur),
    path('auteurs/<int:id>/supprimer/', views.supprimer_auteur),

    # =========================
    # LIVRES
    # =========================
    path('livres/', views.ListeLivresView.as_view()),
    path('livres/<int:id>/', views.DetailLivreView.as_view()),

    # =========================
    # EMPRUNTS (fonctionnel)
    # =========================
    path('emprunts/', views.liste_emprunts),
    path('emprunts/creer/', views.creer_emprunt),
    path('emprunts/<int:id>/', views.detail_emprunt),
    path('emprunts/<int:id>/retourner/', views.retourner_emprunt),
    path('emprunts/<int:id>/supprimer/', views.supprimer_emprunt),

    # =========================
    # EMPRUNTS (class-based)
    # =========================
    path('v2/emprunts/', views.ListeEmpruntsView.as_view()),
    path('v2/emprunts/<int:id>/', views.DetailEmpruntView.as_view()),

    # =========================
    # ROUTES SPECIALES
    # =========================
    path('livres/auteur/<int:auteur_id>/', views.livres_par_auteur),
    path('emprunts/utilisateur/<str:nom>/', views.emprunts_par_utilisateur),

 path('', views.home),
path('auteurs-page/', views.auteurs_page),
path('livres-page/', views.livres_page),
path('emprunts-page/', views.emprunts_page),

path('livres-page/<int:id>/', views.livre_detail_page),
]