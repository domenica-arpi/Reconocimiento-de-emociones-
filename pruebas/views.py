import os
from django.shortcuts import render
from django.conf import settings


def report_view(request):
    """Muestra el contenido de pruebas/report.md y lista las evidencias guardadas."""
    project_root = settings.BASE_DIR if hasattr(settings, 'BASE_DIR') else os.path.dirname(os.path.dirname(__file__))
    report_path = os.path.join(project_root, 'pruebas', 'report.md')
    evidence_dir = os.path.join(project_root, 'pruebas', 'evidence')

    report_text = ''
    if os.path.exists(report_path):
        with open(report_path, 'r', encoding='utf-8') as f:
            report_text = f.read()

    evidences = []
    if os.path.isdir(evidence_dir):
        for name in sorted(os.listdir(evidence_dir)):
            path = os.path.join('pruebas', 'evidence', name)
            evidences.append({'name': name, 'url': '/' + path.replace('\\', '/')})

    return render(request, 'pruebas/report.html', {'report': report_text, 'evidences': evidences})
