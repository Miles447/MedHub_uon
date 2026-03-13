from django.shortcuts import render, get_object_or_404, redirect
from .models import Quiz, Question
# Quiz list view
# views.py
from django.shortcuts import redirect



def quiz_redirect(request, pk):
    return redirect('quiz_detail_page', pk=pk, qnum=1)

def quiz_list(request):
    quizzes = Quiz.objects.all()
    return render(request, 'quizzes/quiz_list.html', {'quizzes': quizzes})

def quiz_detail(request, pk, qnum=1):
    quiz = get_object_or_404(Quiz, pk=pk)
    total_questions = quiz.questions.count()
    question = quiz.questions.all()[qnum-1]  # get current question

    # Store score in session
    score = request.session.get(f'score_{quiz.id}', 0)

    if request.method == "POST":
        selected = request.POST.get('answer')
        if selected and int(selected) == question.correct_option:
            score += 1
            request.session[f'score_{quiz.id}'] = score

        # Move to next question
        if qnum < total_questions:
            return redirect('quiz_detail_page', pk=quiz.id, qnum=qnum+1)
        else:
            final_score = score
            # Clear session score
            del request.session[f'score_{quiz.id}']
            return render(request, 'quizzes/quiz_result.html', {
                'quiz': quiz,
                'score': final_score,
                'total_questions': total_questions
            })

    return render(request, 'quizzes/quiz_question.html', {
        'quiz': quiz,
        'question': question,
        'qnum': qnum,
        'total_questions': total_questions
    })
