from .forms import QuestionForm
from django.shortcuts import redirect, render, get_object_or_404
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import Question, Choix
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.forms import AuthenticationForm
from django.core.exceptions import PermissionDenied

def is_superuser(user):
    return user.is_superuser

@login_required
@user_passes_test(is_superuser)
def supprimer_sondage(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    question.delete()
    return redirect('sondages:index')

def connexion(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('sondages:index')
    else:
        form = AuthenticationForm()
    
    return render(request, 'sondages/connexion.html', {'form': form})

def index(request):
    latest_question_list = Question.objects.order_by('-pub_date')[:5]
    return render(request, 'sondages/index.html', {'latest_question_list': latest_question_list})


def detail(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, 'sondages/detail.html', {'question': question})

def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choix = question.choix_set.get(pk=request.POST['choix'])
    except (KeyError, Choix.DoesNotExist):
        return render(request, 'sondages/detail.html', {
            'question': question,
            'error_message': "Vous n'avez rien sélectionné.",
        })
    else:
        selected_choix.votes += 1
        selected_choix.save()
        return HttpResponseRedirect(reverse('sondages:resultats', args=(question.id,)))

def resultats(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, 'sondages/resultats.html', {'question': question})

@login_required
@user_passes_test(lambda u: hasattr(u, 'profilutilisateur') and (u.profilutilisateur.role == "Créateur" or u.is_superuser))
def ajouter_sondage(request):
    if request.method == "POST":
        question_form = QuestionForm(request.POST)
        choix_texts = request.POST.getlist("choix_text")

        if question_form.is_valid():
            question = question_form.save(commit=False)
            question.createur = request.user  # Définit le créateur automatiquement
            question.save()
            for choix_text in choix_texts:
                if choix_text.strip() != "":
                    Choix.objects.create(question=question, choix_text=choix_text)
            return redirect('sondages:index')
    else:
        question_form = QuestionForm()

    return render(request, 'sondages/ajouter.html', {
        'question_form': question_form,
    })

def connexion(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        print("Nom d'utilisateur saisi :", username)
        print("Mot de passe saisi :", password)
        
        user = authenticate(request, username=username, password=password)
        print("Utilisateur authentifié :", user)
        
        if user is not None:
            login(request, user)
            return redirect('sondages:index')
        else:
            return render(request, 'sondages/connexion.html', {
                'error': "Nom d'utilisateur ou mot de passe incorrect."
            })

    return render(request, 'sondages/connexion.html')



@login_required
def supprimer_sondage(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    
    if request.user == question.createur or request.user.is_superuser:
        if request.method == "POST":
            question.delete()
            return redirect('sondages:index')
    else:
        raise PermissionDenied("Vous n'avez pas la permission de supprimer ce sondage.")
    
    return redirect('sondages:detail', question_id=question_id)

def user_logout(request):
    logout(request)
    return redirect('login')


def permission_denied_view(request, exception=None):
    return render(request, 'sondages/403.html', status=403)