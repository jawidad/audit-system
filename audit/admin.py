from django.contrib import admin
from .models import *
from django.contrib import admin
from .models import Audit

admin.site.register(Filiere)
admin.site.register(Groupe)
admin.site.register(Formateur)  
admin.site.register(Module)
#admin.site.register(Audit)
admin.site.register(AuditeurFormateur)


from django.contrib import admin
from .models import Audit
from django.utils.html import format_html

@admin.register(Audit)
class AuditAdmin(admin.ModelAdmin):
    list_display = ('module', 'auditeur', 'stagiaires', 'liste', 'date', 'export_pdf')

    def export_pdf(self, obj):
        return format_html(
            '<a class="button" href="/export-pdf/{}/">📄 PDF</a>',
            obj.id
        )

    export_pdf.short_description = "Exporter"