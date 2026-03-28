from django.conf import settings
from django.shortcuts import render
from .models import Module, AuditeurFormateur
from django.shortcuts import render, get_object_or_404, redirect
from .models import Module, Audit
import json
from django.contrib.auth.decorators import login_required

def mes_audits(request):

    formateurs = AuditeurFormateur.objects.filter(
        auditeur=request.user
    ).values_list('formateur', flat=True)

    modules = Module.objects.filter(formateur__in=formateurs)

    return render(request, 'audit/mes_audits.html', {'modules': modules})

from django.shortcuts import redirect

def audit_module(request, module_id):

    module = get_object_or_404(Module, id=module_id)
    if request.method == "POST":
        copies = int(request.POST.get("copies",0))
        enonce = request.POST.get("enonce") == "on"
        bareme = int(request.POST.get('bareme', 20))
        remarque = request.POST.get("remarque")
        type_exam = request.POST.get("type_exam")
        stagiaires = int(request.POST.get('stagiaires', 0))
        liste = True if request.POST.get('liste') else False

        Audit.objects.create(
            module=module,
            auditeur=request.user,
            copies=copies,
            enonce=enonce,
            bareme=bareme,
            remarque=remarque,
            type_exam=type_exam,
            statut="Audité",
            stagiaires = stagiaires,
        )
        #REDIRECTION DASHBOARD
        return redirect('dashboard')

    return render(request, 'audit/audit_form.html', {'module': module})

from django.shortcuts import render
from .models import Formateur, Module

@login_required
def choisir_formateur(request):

    formateurs = Formateur.objects.all()

    if request.method == "POST":
        formateur_id = request.POST.get("formateur")
        modules = Module.objects.filter(formateur_id=formateur_id)

   #    return render(request, 'audit/audit_modules.html', {
    #        'modules': modules
        return render(request, 'audit/choisir_formateur.html', {
        'formateurs': formateurs
        })

    return render(request, 'audit/choisir_formateur.html', {
        'formateurs': formateurs
    })

from django.shortcuts import render, redirect
from .models import Formateur, Module, Audit

def audit_formateur(request):

    if request.method == "POST":

        formateur_id = request.POST.get("formateur")
        modules = Module.objects.filter(formateur_id=formateur_id)

        for module in modules:
            Audit.objects.create(
                module=module,
                auditeur=request.user,
                type_exam="CC",
                statut="Audité"
            )

        return redirect('/mes-audits/')

    formateurs = Formateur.objects.all()
    return render(request, 'audit/audit_formateur.html', {'formateurs': formateurs})

from .models import AuditeurFormateur, Formateur

def choisir_formateur(request):

    # récupérer formateurs assignés à cet auditeur
    formateurs_ids = AuditeurFormateur.objects.filter(
        auditeur=request.user
    ).values_list('formateur', flat=True)

    formateurs = Formateur.objects.filter(id__in=formateurs_ids)

    return render(request, 'audit/choisir_formateur.html', {
        'formateurs': formateurs
    })

from django.shortcuts import render
from .models import Module, Formateur

@login_required
def modules_formateur(request, formateur_id):
    formateur = Formateur.objects.get(id=formateur_id)

    modules = Module.objects.filter(formateur=formateur)

    return render(request, 'audit/modules_formateur.html', {
        'modules': modules,
        'formateur': formateur
    })

from django.shortcuts import render, get_object_or_404
from .models import Module, Formateur

def modules_formateur(request, formateur_id):
    formateur = get_object_or_404(Formateur, id=formateur_id)

    modules = Module.objects.filter(formateur=formateur)

    return render(request, 'audit/modules_formateur.html', {
        'modules': modules,
        'formateur': formateur
    })

from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Count
from .models import Audit, Module, Formateur

@login_required
def dashboard(request):

    user = request.user
    formateur = Formateur.objects.get(user=user)

    audits_effectues = Audit.objects.filter(auditeur=user)
    modules = Module.objects.filter(formateur=formateur)
    audits_recus = Audit.objects.filter(module__in=modules)

    total_effectues = audits_effectues.count()
    total_recus = audits_recus.count()

    moyenne = audits_recus.aggregate(Avg('bareme'))['bareme__avg']

    stats_type = list(
        audits_recus.values('type_exam')
        .annotate(total=Count('id'))
    )

    stats_modules = list(
        audits_recus.values('module__nom')
        .annotate(total=Count('id'))
    )

    context = {
        'total_effectues': total_effectues,
        'total_recus': total_recus,
        'moyenne': round(moyenne, 2) if moyenne else 0,
        'stats_type': stats_type,
        'stats_modules': stats_modules,
    }
    
    formateur = Formateur.objects.get(user=request.user)

    #audits = Audit.objects.filter(auditeur_formateur=formateur)
    
    audits = Audit.objects.filter(auditeur=request.user)
    nb_audits = audits.count()

    return render(request, 'audit/dashboard.html', {
        'nb_audits': nb_audits,
        'audits': audits
    })

    return render(request, 'audit/dashboard.html', context)

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from django.http import HttpResponse
import os

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from django.http import HttpResponse
from django.conf import settings
import os

def export_audit_pdf(request, audit_id):
    audit = Audit.objects.get(id=audit_id)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="audit_{audit.id}.pdf"'

    doc = SimpleDocTemplate(response)
    styles = getSampleStyleSheet()

    elements = []

    # =========================
    # 🎯 HEADER (LOGO + TEXTE)
    # =========================
    logo_path = os.path.join(settings.BASE_DIR, "audit_system", "static", "logo_ofppt.png")

    logo = None
    if os.path.exists(logo_path):
        logo = Image(logo_path, width=160, height=80)

    header_data = [
        [
            logo,
            Paragraph("<br/>ISTA NTIC SAFI", styles['Title'])
        ]
    ]

    header_table = Table(header_data, colWidths=[90, 400])
    elements.append(header_table)
    elements.append(Spacer(1, 20))

    # =========================
    # 🎯 TITRE
    # =========================
    title_style = ParagraphStyle(
        name="TitleCenter",
        parent=styles['Title'],
        alignment=1  # centré
    )

    elements.append(Paragraph("PV D'AUTO AUDIT", title_style))
    elements.append(Spacer(1, 25))

    # =========================
    # 🎯 AUDITEUR
    # =========================
    auditeur = audit.auditeur.get_full_name()
    if not auditeur:
        auditeur = audit.auditeur.username

    # =========================
    # 🎯 TABLEAU
    # =========================
    data = [
        ["Module", audit.module.nom],
        ["Groupe", audit.module.groupe.nom],
        ["Formateur", audit.module.formateur.nom],
        ["Auditeur", auditeur],
        ["Date", audit.date.strftime("%d/%m/%Y %H:%M")],
        ["Nombre de stagiaires", audit.stagiaires],
        ["Nombre de copies", audit.copies],
        ["Liste d’émargement", "Oui" if audit.liste else "Non"],
        ["Barème", f"/{audit.bareme}"],
    ]

    table = Table(data, colWidths=[200, 300])

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
        ('TEXTCOLOR', (0,0), (-1,-1), colors.black),

        ('FONTNAME', (0,0), (-1,-1), 'Helvetica-Bold'),

        ('GRID', (0,0), (-1,-1), 1, colors.black),

        ('PADDING', (0,0), (-1,-1), 10),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 25))

    # =========================
    # 🎯 REMARQUES
    # =========================
    elements.append(Paragraph("<b>Remarques :</b>", styles['Heading2']))
    elements.append(Spacer(1, 10))
    elements.append(Paragraph(audit.remarque or "-", styles['Normal']))

    elements.append(Spacer(1, 40))

    # =========================
    # 🎯 SIGNATURE
    # =========================
    signature_table = Table([
        ["Signature de l’auditeur", "Cachet de l’établissement"],
        ["", ""]
    ], colWidths=[250, 250])

    signature_table.setStyle(TableStyle([
        ('LINEABOVE', (0,1), (0,1), 1, colors.black),
        ('LINEABOVE', (1,1), (1,1), 1, colors.black),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('PADDING', (0,0), (-1,-1), 20),
    ]))

    elements.append(signature_table)

    # =========================
    # 🎯 BUILD PDF
    # =========================
    doc.build(elements)

    return response