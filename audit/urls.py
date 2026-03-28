from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('mes-audits/', views.mes_audits, name='mes_audits'),
    path('audit/<int:module_id>/', views.audit_module),
    path('choisir-formateur/', views.choisir_formateur, name='choisir_formateur'),
    path('audit-formateur/', views.audit_formateur),
    #---path('choisir-formateur/', views.choisir_formateur),
    #path('modules-formateur/', views.modules_formateur),
    path('modules-formateur/<int:formateur_id>/', views.modules_formateur, name='modules_formateur'),
    path('audit/<int:module_id>/', views.audit_module),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('export-pdf/<int:audit_id>/', views.export_audit_pdf, name='export_pdf'),
    
    
]
