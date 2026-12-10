
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.utils import timezone
from .models import Mantra, JapHistory


@login_required
def dashboard(request):
    mantras = Mantra.objects.all()
    selected_mantra_id = request.GET.get("mantra")

    if request.method == "POST":
        action = request.POST.get("action")
        mantra_id = request.POST.get("mantra")

        mantra = Mantra.objects.get(id=mantra_id)

        history, created = JapHistory.objects.get_or_create(
            user=request.user,
            mantra=mantra,
            jap_date=timezone.localdate(),
            defaults={"jap_count": 0, "completed_malas": 0}
        )

        if action == "add":
            history.jap_count += 1

        elif action == "reset":
            history.jap_count = 0

        history.completed_malas = history.jap_count // 108
        history.save()

        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            return JsonResponse({
                "jap_count": history.jap_count,
                "completed_malas": history.completed_malas,
                "progress": history.jap_count % 108
            })

        return redirect(f"/?mantra={mantra_id}")

    selected_mantra = None
    history = None

    if selected_mantra_id:
        selected_mantra = Mantra.objects.filter(
            id=selected_mantra_id
        ).first()

        if selected_mantra:
            history = JapHistory.objects.filter(
                user=request.user,
                mantra=selected_mantra,
                jap_date=timezone.localdate()
            ).first()

    return render(request, "counter/dashboard.html", {
        "mantras": mantras,
        "selected_mantra": selected_mantra,
        "history": history,
    })
